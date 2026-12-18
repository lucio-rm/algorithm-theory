# Streaming Algorithms & Linear Sketches — Standardized Exercise Set (`problems.md`)

**Module**: [`02-advanced-tda/streaming-algorithms-and-linear-sketches`](../README.md)  
**Companion Implementation**: [`streaming_sketches.py`](../streaming_sketches.py)  
**Distribution**: Exactly 15 problems across the 6-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 5, `Level 4`: 5, `Level 5`: 3).  
**Instructions**: Attempt each problem independently and record your derivation in your personal workspace before consulting [`solutions.md`](solutions.md).  

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Morris Counter & Flajolet-Martin Distinct Elements Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace Morris's probabilistic counter (increment with probability $2^{-X}$) on a stream of 16 events.
- **Audit Criteria**: Unbiased expectation $\mathbb{E}[2^X - 1] = n$ and variance bound verified.
- **Statement**:
  In Robert Morris's (1978) approximate counting algorithm, an integer counter $X$ is initialized to $0$. When an increment event arrives, $X \leftarrow X + 1$ with probability $2^{-X}$, and remains unchanged with probability $1 - 2^{-X}$. The unbiased estimator for stream length $n$ is $\hat{n} = 2^X - 1$.
  1. **(a)** Prove by induction on $n \ge 0$ that $\mathbb{E}[2^{X_n} - 1] = n$, where $X_n$ is the random register value after $n$ stream increments.
  2. **(b)** Compute the exact variance $\text{Var}(2^{X_n} - 1) = \frac{n(n - 1)}{2}$, and deduce the relative standard deviation $\frac{\sqrt{\text{Var}(\hat{n})}}{n} \le \frac{1}{\sqrt{2}}$.
  3. **(c)** Execute a concrete manual step-by-step trace on a stream of $n = 16$ events using a specified sequence of Bernoulli outcomes, showing the counter register $X$, transition probabilities $p = 2^{-X}$, and estimates $\hat{n} = 2^X - 1$.

<details>
<summary><strong>Hint for Exercise 1</strong></summary>
For part (a), condition on $X_n$: $\mathbb{E}[2^{X_{n+1}} \mid X_n = k] = 2^{k+1} 2^{-k} + 2^k (1 - 2^{-k}) = 2 + 2^k - 1 = 2^k + 1$. Taking expectation over $X_n$ gives $\mathbb{E}[2^{X_{n+1}}] = \mathbb{E}[2^{X_n}] + 1$.
</details>

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Alon-Matias-Szegedy (AMS) F_2 Sketch Implementation
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement AMS sketch with 4-wise independent Rademacher variables and median-of-means array.
- **Audit Criteria**: Expectation $\mathbb{E}[Z] = F_2$ and variance $\text{Var}(Z) \le 2 F_2^2$ verified.
- **Statement**:
  Let $x \in \mathbb{R}^U$ be a frequency vector updated by turnstile stream events $(i, \Delta)$. The Alon-Matias-Szegedy (AMS 1999) Tug-of-War sketch maintains linear sketch $Y = \sum_{i \in U} x_i \sigma(i)$, where $\sigma: U \to \{-1, +1\}$ is drawn from a 4-wise independent hash family. The basic estimator is $Z = Y^2$.
  1. **(a)** Prove that $\mathbb{E}[Z] = F_2 = \sum_{i=1}^{|U|} x_i^2 = \|x\|_2^2$, requiring only 2-wise independence of signs $\sigma(i)$.
  2. **(b)** Prove that $\text{Var}(Z) \le 2 F_2^2$, demonstrating why 4-wise independence is strictly required to eliminate cross-product expectations $\mathbb{E}[\sigma(i) \sigma(j) \sigma(k) \sigma(l)]$.
  3. **(c)** Show how taking the average of $k = \lceil 8/\epsilon^2 \rceil$ independent estimators followed by the median of $d = \lceil 2 \ln(1/\delta) \rceil$ averages guarantees a $(1 \pm \epsilon)$-approximation to $F_2$ with probability at least $1 - \delta$.

<details>
<summary><strong>Hint for Exercise 2</strong></summary>
Expand $Y^2 = \sum_i x_i^2 \sigma(i)^2 + 2 \sum_{i < j} x_i x_j \sigma(i) \sigma(j)$. Since $\sigma(i)^2 = 1$ and $\mathbb{E}[\sigma(i)\sigma(j)] = 0$, $\mathbb{E}[Y^2] = F_2$. For variance, expand $Y^4 = \sum_{i,j,k,l} x_i x_j x_k x_l \sigma(i)\sigma(j)\sigma(k)\sigma(l)$. Non-zero terms arise only when indices pair up: $i = j = k = l$ or pairs $\{i, j\} = \{k, l\}$.
</details>

---

## Level 2 — Structural Variants & Core Problem Solving (5 Problems)

### Exercise 3: Cormode-Muthukrishnan Count-Min Sketch Analysis
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the point query bound: $\hat{x}_i \le x_i + \epsilon \|x\|_1$ with probability $1 - \delta$.
- **Audit Criteria**: Markov inequality application on collision indicator variables verified.
- **Statement**:
  The Count-Min sketch (Cormode & Muthukrishnan 2005) uses a $d \times w$ array of counters $C$, with $d = \lceil \ln(1/\delta) \rceil$ and $w = \lceil e/\epsilon \rceil$. For each row $j \in \{1, \dots, d\}$, an independent 2-wise independent hash function $h_j: U \to \{0, \dots, w-1\}$ routes updates. On update $(i, c)$ with $c > 0$, $C[j, h_j(i)] \leftarrow C[j, h_j(i)] + c$. The point query estimate is $\hat{x}_i = \min_{1 \le j \le d} C[j, h_j(i)]$.
  1. **(a)** Prove that for any item $i$, $\hat{x}_i \ge x_i$ deterministically in non-negative streams.
  2. **(b)** Define collision indicator $I_{i, k, j} = \mathbf{1}[h_j(i) = h_j(k)]$ for $k \ne i$. Show that the expected overestimation in row $j$ satisfies $\mathbb{E}[C[j, h_j(i)] - x_i] \le \frac{\|x\|_1}{w} \le \frac{\epsilon}{e} \|x\|_1$.
  3. **(c)** Apply Markov's inequality to prove that $\Pr[C[j, h_j(i)] > x_i + \epsilon \|x\|_1] \le \frac{1}{e}$. Deduce that taking the minimum across $d$ rows fails with probability at most $(1/e)^d \le \delta$.

<details>
<summary><strong>Hint for Exercise 3</strong></summary>
$C[j, h_j(i)] = x_i + \sum_{k \ne i} x_k I_{i, k, j}$. By pairwise independence, $\mathbb{E}[I_{i, k, j}] = 1/w$. By linearity of expectation, $\mathbb{E}[\sum_{k \ne i} x_k I_{i, k, j}] = \sum_{k \ne i} x_k (1/w) \le \|x\|_1 / w$. Apply Markov with threshold $\epsilon \|x\|_1$.
</details>

---

### Exercise 4: Misra-Gries Heavy Hitters Deterministic Bound
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove that Misra-Gries with $k$ counters returns all elements with frequency $> m/(k+1)$.
- **Audit Criteria**: Invariant: sum of all counters $\le m - (k+1) \times \text{total\_decrements}$ verified.
- **Statement**:
  In a cash-register stream of $m$ items, the Misra-Gries (1982) summary maintains at most $k$ distinct keys and associated positive counters. When a new item $x$ arrives: if $x$ is stored, increment its counter; if $x$ is not stored and fewer than $k$ keys are held, insert $x$ with count $1$; if $k$ keys are held and $x$ is absent, decrement all $k$ counters by $1$ and discard any that reach zero.
  1. **(a)** Let $D$ be the total number of decrement steps performed over the stream. Prove that the sum of counters currently stored satisfies $\sum_{y \in \text{keys}} C[y] \le m - (k + 1) D$.
  2. **(b)** Deduce that $D \le \frac{m}{k + 1}$, and prove for every item $x$ that its true frequency $f_x$ satisfies $C[x] \le f_x \le C[x] + \frac{m}{k + 1}$ (where $C[x] = 0$ if $x$ is not stored).
  3. **(c)** Prove that if $f_x > \frac{m}{k + 1}$, $x$ is guaranteed to be present in the summary at the end of the stream.

<details>
<summary><strong>Hint for Exercise 4</strong></summary>
Each decrement step accounts for $k+1$ distinct elements consumed: the $k$ elements in the dictionary whose counters were decremented, plus the newly arrived element that was not inserted. Thus $(k+1) D$ stream tokens are discarded.
</details>

---

### Exercise 5: HyperLogLog Cardinality Estimation via Harmonic Mean
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze Flajolet et al. (2007) HyperLogLog estimator and bias correction factor $\alpha_m$.
- **Audit Criteria**: Leading zeros distribution $\Pr[R(x) = k] = 2^{-k}$ and standard error $1.04/\sqrt{m}$ verified.
- **Statement**:
  HyperLogLog hashes stream items to 64-bit integers with a uniform hash $h$. The first $p$ bits select one of $m = 2^p$ registers $M[0, \dots, m-1]$, and the remaining $64 - p$ bits are examined for the position of the first 1-bit, $\rho(w) \in \{1, 2, \dots\}$. The register maintains $M[j] = \max_{x: \text{bucket}(x) = j} \rho(w_x)$.
  1. **(a)** For a single geometric hash of distinct elements, show why the geometric mean or maximum estimator is susceptible to extreme outliers, whereas the harmonic mean $Z = \left( \sum_{j=0}^{m-1} 2^{-M[j]} \right)^{-1}$ dampens the effect of large fluctuations.
  2. **(b)** Write the raw HLL indicator estimator $E = \alpha_m m^2 Z$. State the normalization constant $\alpha_m = \left( m \int_0^\infty \left( \log_2 \left( \frac{2 + u}{1 + u} \right) \right)^m du \right)^{-1}$ and verify that $\alpha_{64} \approx 0.709$.
  3. **(c)** Detail the two boundary corrections: Linear Counting for small cardinalities $E < \frac{5}{2} m$ with empty registers $V$, and 64-bit saturation correction for large cardinalities.

<details>
<summary><strong>Hint for Exercise 5</strong></summary>
The harmonic mean averages the inverses $2^{-M[j]}$. A single abnormally large register $M[j] = 30$ contributes $2^{-30} \approx 0$ to the sum $\sum 2^{-M[j]}$, barely shifting the harmonic mean compared to an arithmetic average.
</details>

---

### Exercise 6: Linear Sketching Equivalence in the Turnstile Model
- **Difficulty**: `Level 2`
- **Problem Focus**: Prove the Li-Nguyen-Woodruff (STOC 2014) theorem: any turnstile streaming algorithm is equivalent to a linear sketch $y = Ax$.
- **Audit Criteria**: Homomorphic merge $A(x_1 + x_2) = Ax_1 + Ax_2$ analyzed.
- **Statement**:
  In the turnstile streaming model, an underlying vector $x \in \mathbb{R}^n$ is updated by increments/decrements. A linear sketch algorithm maintains $y = A x \in \mathbb{R}^k$ for a random matrix $A \in \mathbb{R}^{k \times n}$.
  1. **(a)** Prove that linear sketches admit trivial homomorphic merging: given sketches $y_1 = A x_1$ and $y_2 = A x_2$ computed independently on two distributed streams, the sketch of the combined stream $x_1 + x_2$ is simply $y_1 + y_2$.
  2. **(b)** State the Li-Nguyen-Woodruff (2014) theorem: any streaming algorithm for a linear problem operating under turnstile updates that succeeds with probability $1 - \delta$ can be replaced by a linear sketch $A$ of identical space complexity up to constant factors.
  3. **(c)** Contrast this with the insert-only model, and give a concrete algorithmic problem (e.g., finding the first non-zero element or distinct elements without deletions) where insert-only algorithms can use non-linear state while turnstile requires linear sketching.

<details>
<summary><strong>Hint for Exercise 6</strong></summary>
If an algorithm uses non-linear state $S(x)$ in the turnstile model, an adversary could stream $x$, then cancel it with $-x$. The memory state must return to the initial state $S(0)$, forcing the state transitions to form an abelian group representation isomorphic to matrix multiplication over a field.
</details>

---

### Exercise 7: Count-Sketch: F_2-Error Point Queries (Charikar et al.)
- **Difficulty**: `Level 2`
- **Problem Focus**: Analyze the Count-Sketch algorithm and prove the tighter error bound $\hat{x}_i = x_i \pm \epsilon \|x\|_2$.
- **Audit Criteria**: 2-wise independent hash $h(x)$ and Rademacher $s(x)$ variance cancellation verified.
- **Statement**:
  Charikar, Chen, and Farach-Colton (2004) introduced Count-Sketch, which uses an array of $d \times w$ counters, with 2-wise independent bucket hash $h_j: U \to \{0, \dots, w-1\}$ and 2-wise independent Rademacher hash $s_j: U \to \{-1, +1\}$. On update $(i, c)$, $C[j, h_j(i)] \leftarrow C[j, h_j(i)] + c \cdot s_j(i)$. The point query estimate in row $j$ is $Z_{i, j} = s_j(i) C[j, h_j(i)]$, and the final estimate is $\hat{x}_i = \text{median}_{1 \le j \le d} Z_{i, j}$.
  1. **(a)** Show that $Z_{i, j} = x_i + \sum_{k \ne i} x_k s_j(i) s_j(k) \mathbf{1}[h_j(k) = h_j(i)]$. Prove that $\mathbb{E}[Z_{i, j}] = x_i$.
  2. **(b)** Prove that $\text{Var}(Z_{i, j}) \le \frac{F_2 - x_i^2}{w} \le \frac{\|x\|_2^2}{w}$.
  3. **(c)** Setting $w = \lceil 3/\epsilon^2 \rceil$ and $d = O(\log(1/\delta))$, apply Chebyshev's inequality and Chernoff bounds on the median to prove $|\hat{x}_i - x_i| \le \epsilon \|x\|_2$ with probability $\ge 1 - \delta$. Contrast this $\|x\|_2$ bound with Count-Min's $\|x\|_1$ bound on vectors with heavy tails.

<details>
<summary><strong>Hint for Exercise 7</strong></summary>
For variance, notice that $s_j(i) s_j(k)$ has mean zero and variance 1 when $k \ne i$. Since $s_j$ and $h_j$ are pairwise independent, $\mathbb{E}[(s_j(i)s_j(k))^2 \mathbf{1}[h_j(k)=h_j(i)]] = 1 \cdot (1/w) = 1/w$. Cross terms between distinct $k \ne l$ have expectation zero.
</details>

---

## Level 4 — Advanced Theoretical Extensions & Hardness (5 Problems)

### Exercise 8: Communication Complexity Lower Bound: Set Disjointness to F_0
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove an $\Omega(n)$ space lower bound for exact distinct elements via one-way reduction from $\text{DISJ}_n$.
- **Audit Criteria**: Alice sends sketch state, Bob evaluates $F_0(A \cup B) = |A| + |B| - |A \cap B|$ verified.
- **Statement**:
  In the two-player one-way communication model, Alice holds $A \subseteq \{1, \dots, n\}$ and Bob holds $B \subseteq \{1, \dots, n\}$. Alice sends a single message $M(A)$ to Bob, who must decide whether $A \cap B = \emptyset$. It is well known that $R(\text{DISJ}_n) = \Omega(n)$ bits.
  1. **(a)** Suppose there exists a streaming algorithm that computes the exact number of distinct elements $F_0$ on a stream of length $\le 2n$ using $S(n)$ bits of memory. Describe Alice's and Bob's protocol to solve $\text{DISJ}_n$.
  2. **(b)** Show that Bob can compute $|A \cap B|$ exactly from $|A|$, $|B|$, and the streaming state after feeding $A$ then $B$. Deduce that $S(n) = \Omega(n)$.
  3. **(c)** Extend this reduction to show that any deterministic streaming algorithm achieving a $(1 \pm \epsilon)$-approximation to $F_0$ requires $\Omega(n)$ space, proving that randomization is strictly mandatory for sublinear space.

<details>
<summary><strong>Hint for Exercise 8</strong></summary>
Alice feeds her set $A$ into the streaming algorithm, then transmits the memory state to Bob (using $S(n)$ bits). Bob continues the stream with his set $B$. The final distinct count is $F_0(A \cup B) = |A| + |B| - |A \cap B|$. Since Bob knows $|B|$ and Alice can send $|A|$ in $\lceil \log_2 n \rceil$ bits, Bob computes $|A \cap B| = |A| + |B| - F_0$.
</details>

---

### Exercise 9: The F_k Moment Phase Transition: Omega(n^{1 - 2/k}) Space
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove the Bar-Yossef et al. (BJKS 2004) lower bound for $F_k$ ($k \ge 3$) via multiparty set disjointness.
- **Audit Criteria**: Information statistics and Hellinger distance divergence bounds analyzed.
- **Statement**:
  For frequency moments $F_k = \sum_{i=1}^n x_i^k$, the space complexity undergoes a sharp phase transition: $F_0, F_1, F_2$ admit polylogarithmic space $O(\epsilon^{-2} \log n)$, whereas for $k > 2$, polynomial space $n^{1 - 2/k}$ is required.
  1. **(a)** Formulate the $t$-party Set Disjointness communication problem where players receive subsets $S_1, \dots, S_t \subseteq \{1, \dots, n\}$ that are either pairwise disjoint or share a unique element.
  2. **(b)** Setting $t = n^{1/k}$, show that when the sets are disjoint, $F_k = \sum_{i} x_i^k = O(n)$; but when they intersect at an element $i^*$, $x_{i^*} = t = n^{1/k} \implies x_{i^*}^k = n$.
  3. **(c)** Using information complexity and the cut-and-paste property of the Hellinger distance, prove that distinguishing $F_k$ requires $\Omega(n / t^2) = \Omega(n^{1 - 2/k})$ bits of memory.

<details>
<summary><strong>Hint for Exercise 9</strong></summary>
When $i^*$ exists, $F_k \ge t^k = (n^{1/k})^k = n$. When disjoint, all frequencies are small ($x_i \le 1$ under suitable hard distributions), so $F_k \le n$. The ratio is separated by a constant factor, so any constant-factor approximation to $F_k$ solves $t$-party disjointness.
</details>

---

### Exercise 10: Hardt-Woodruff Nullspace Attack on Adaptive Linear Sketches
- **Difficulty**: `Level 4`
- **Problem Focus**: Prove that an adaptive adversary learns the row space of sketch matrix $A$ in $O(m)$ queries and produces attack vector $z \in \ker(A)$.
- **Audit Criteria**: Gram matrix reconstruction via polarization identity verified.
- **Statement**:
  Let $A \in \mathbb{R}^{m \times n}$ with $m \ll n$ be a secret linear sketch matrix used to estimate Euclidean norms $\|x\|_2 \approx \|Ax\|_2$. In the non-adaptive model, $x$ is chosen independently of $A$. In the adaptive model (Hardt & Woodruff STOC 2013), an attacker queries vectors $q_1, q_2, \dots$ and receives estimates $\hat{N}(q_t) \approx \|A q_t\|_2$.
  1. **(a)** Using the polarization identity $\langle A u, A v \rangle = \frac{1}{4} \left( \|A(u + v)\|^2 - \|A(u - v)\|^2 \right)$, describe how the adversary reconstructs the entries of the Gram matrix $G = A^T A$ along probed directions.
  2. **(b)** Show how an adversary querying $O(m)$ orthogonal vectors uncovers $m$ linearly independent rows in the row span of $A$.
  3. **(c)** Show how the adversary constructs a non-zero vector $z \in \mathbb{R}^n$ with $\|z\|_2 = 1$ such that $A z = 0$ (i.e., $z \in \ker(A)$). Explain why feeding $z$ into the stream completely fools the sketch ($\hat{N}(z) = 0$ while $\|z\|_2 = 1$).

<details>
<summary><strong>Hint for Exercise 10</strong></summary>
By querying standard basis vectors $e_i$ and combinations $e_i + e_j$, the adversary estimates the matrix elements $(A^T A)_{i, j}$. Since $\text{rank}(A) \le m$, the nullspace $\ker(A)$ has dimension at least $n - m \gg 0$. Once the row space is determined, Gram-Schmidt orthogonalization yields a non-trivial vector in $\ker(A)$.
</details>

---

### Exercise 11: Differentially Private Defense for Robust Streaming (Hassidim et al. 2020)
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze how a DP Exponential Mechanism over $K$ internal sketches resists adaptive query attacks.
- **Audit Criteria**: Advanced adaptive composition theorem and flip-number scaling $K = O(\sqrt{\lambda})$ verified.
- **Statement**:
  Ben-Eliezer et al. (STOC 2020) and Hassidim et al. (NeurIPS 2020) proved that Differential Privacy (DP) protects streaming algorithms against adaptive adversaries. The mechanism maintains $K$ independent randomized sketches $S_1, \dots, S_K$ running concurrently.
  1. **(a)** Define $\epsilon_{DP}$-differential privacy in the query response setting, and explain why private responses prevent the adversary from learning the secret random seeds of the internal sketches.
  2. **(b)** Describe the "flip mechanism": queries are answered using the current sketch $S_k$ plus calibrated Laplacian noise. A switch (flip) to sketch $S_{k+1}$ occurs only when the empirical difference between sketches exceeds a privacy threshold.
  3. **(c)** Prove that if the total number of flips is bounded by $\lambda$, then setting $K = O(\sqrt{\lambda} \log(1/\delta))$ preserves $(1 \pm \epsilon)$-accuracy across $T$ adaptive queries with high probability.

<details>
<summary><strong>Hint for Exercise 11</strong></summary>
By the post-processing property of DP, any function computed on differentially private outputs remains differentially private. By the Advanced Composition Theorem, answering $T$ queries with privacy parameter $\epsilon' = \epsilon / \sqrt{T}$ bounds total privacy loss, while the threshold mechanism guarantees that only significant shifts trigger state updates.
</details>

---

### Exercise 12: Semi-Streaming Graph Algorithms: Spanners & Maximum Matching
- **Difficulty**: `Level 4`
- **Problem Focus**: Design a single-pass semi-streaming algorithm ($O(n \text{polylog } n)$ space) computing a $(2k-1)$-spanner with $O(n^{1 + 1/k})$ edges.
- **Audit Criteria**: Baswana-Sen randomized spanner construction adapted to streams.
- **Statement**:
  In the semi-streaming model for graph streams $e_1, e_2, \dots, e_m$ on $n$ vertices, space is constrained to $\tilde{O}(n) = O(n \text{polylog } n)$ bits (enough to store a few trees, but far less than the $O(n^2)$ full graph).
  1. **(a)** For unweighted graphs, describe the greedy spanner algorithm: maintain subgraph $H \subseteq G$; on arrival of edge $e = (u, v)$, compute shortest-path distance $d_H(u, v)$; if $d_H(u, v) > 2k - 1$, add $e$ to $H$; otherwise discard $e$.
  2. **(b)** Prove that the resulting graph $H$ is a $(2k - 1)$-multiplicative spanner (i.e., $d_H(u, v) \le (2k - 1) d_G(u, v)$ for all $u, v \in V$).
  3. **(c)** Prove that the girth of $H$ (length of shortest cycle) is at least $2k + 1$. By the Erdős Girth Conjecture (and Bondy-Simonovits theorem), deduce that $|E(H)| = O(n^{1 + 1/k})$, satisfying the semi-streaming memory budget for any constant $k \ge 1$.

<details>
<summary><strong>Hint for Exercise 12</strong></summary>
If an edge $(u, v)$ was rejected, $d_H(u, v) \le 2k - 1$ at the time of rejection, so adding it cannot create a cycle of length $\le 2k$. If an edge was added, it cannot close a cycle of length $\le 2k$ because prior to its addition the endpoints were at distance $> 2k - 1$.
</details>

---

## Level 5 — Doctoral Research & Frontier Formulations (3 Problems)

### Exercise 13: Optimal Distinct Elements Space Complexity: Kane-Nelson-Woodruff
- **Difficulty**: `Level 5`
- **Problem Focus**: Audit the KNW (PODS 2010) proof achieving optimal $O(\epsilon^{-2} + \log n)$ bits for distinct elements.
- **Audit Criteria**: Variable-length bucket hashing and derandomization with expanders analyzed.
- **Statement**:
  Kane, Nelson, and Woodruff (PODS 2010) resolved the long-standing open problem of the optimal bit complexity for $(1 \pm \epsilon)$-approximating $F_0$ with success probability $2/3$, achieving $\Theta(\epsilon^{-2} + \log n)$ bits.
  1. **(a)** Explain why earlier algorithms (Bar-Yossef et al. 2002) required $O(\epsilon^{-2} \log n)$ bits, identifying the source of the redundant $\log n$ factor in storing item hash values.
  2. **(b)** Detail the KNW variable-length bucket trick: show how pairwise independent hashing partitions items into geometric buckets of geometrically decreasing sizes, allowing registers to store only $O(1)$ amortized bits plus an $O(\log(1/\epsilon))$ offset.
  3. **(c)** Audit the derandomization step: explain how an explicit Nisan-Zuckerman PRG or expander graph random walk generates the required pseudo-random hash coefficients using only $O(\log n)$ truly random seed bits.

<details>
<summary><strong>Hint for Exercise 13</strong></summary>
The key insight is that items only need to be hashed to $\text{poly}(1/\epsilon)$ buckets once the stream is subsampled to rate $p \approx \epsilon^2 / n$. Storing indices within a size-$O(\epsilon^{-2})$ universe takes only $O(\log(1/\epsilon))$ bits per sample rather than $O(\log n)$.
</details>

---

### Exercise 14: L_p Testing and Moment Estimation for p in (0, 2)
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze $p$-stable random projections (Cauchy distributions) and non-constructive sketching barriers.
- **Audit Criteria**: Indyk's $p$-stable sketches and median estimation bounds audited.
- **Statement**:
  Piotr Indyk (FOCS 2000 / STOC 2006) introduced linear sketching for $L_p$ norms ($0 < p \le 2$) via strictly $p$-stable distributions $\mathcal{D}_p$, where $\sum_i x_i X_i \sim \|x\|_p X_0$ for independent $X_i \sim \mathcal{D}_p$. For $p = 1$, $\mathcal{D}_1$ is the standard Cauchy distribution with density $f(t) = \frac{1}{\pi (1 + t^2)}$; for $p = 2$, $\mathcal{D}_2$ is the standard Gaussian distribution $\mathcal{N}(0, 1)$.
  1. **(a)** Prove that if $X_1, \dots, X_n \sim \text{Cauchy}(0, 1)$ are i.i.d., then for any vector $x \in \mathbb{R}^n$, the linear combination $Y = \sum_{i=1}^n x_i X_i$ has distribution $\|x\|_1 \cdot \text{Cauchy}(0, 1)$ using characteristic functions $\phi_X(t) = e^{-|t|}$.
  2. **(b)** Explain why the sample mean cannot be used to estimate $\|x\|_1$ (since Cauchy has undefined expectation), and prove that the sample median of $k = O(1/\epsilon^2)$ independent projections yields a $(1 \pm \epsilon)$-estimator.
  3. **(c)** Contrast $p \le 2$ with $p > 2$: explain why no stable distributions exist for $p > 2$, providing mathematical intuition for why $L_p$ sketching transitions from polylogarithmic space to polynomial space $\Omega(n^{1 - 2/p})$.

<details>
<summary><strong>Hint for Exercise 14</strong></summary>
The characteristic function of $\sum x_i X_i$ is $\prod_{i=1}^n \phi_{X_i}(x_i t) = \prod_{i=1}^n e^{-|x_i t|^p} = e^{-(\sum |x_i|^p) |t|^p} = e^{-(\|x\|_p |t|)^p}$. By the Lévy-Khintchine theorem, stable distributions with exponent $p$ only exist for $p \in (0, 2]$. For $p > 2$, the second moment is forced to be finite, which by the Central Limit Theorem forces Gaussian attraction ($p = 2$).
</details>

---

### Exercise 15: Streaming Sliding Window Model & Continual Observation Lower Bounds
- **Difficulty**: `Level 5`
- **Problem Focus**: Investigate space complexity barriers under sliding windows of size $W$ with exponential histograms.
- **Audit Criteria**: Datar-Gionis-Indyk-Motwani (DGIM 2002) framework analyzed.
- **Statement**:
  In the sliding window streaming model, queries must be answered over only the most recent $W$ elements of the stream. Datar, Gionis, Indyk, and Motwani (DGIM 2002) designed the Exponential Histogram framework for counting 1-bits in a bitstream.
  1. **(a)** Formulate the DGIM invariant: buckets of size $2^0, 2^1, 2^2, \dots$ store timestamps of the last bit; for every bucket size except the largest, there are at least $k/2$ and at most $k$ buckets of that size, where $k = \lceil 1/\epsilon \rceil$.
  2. **(b)** Prove that the total space required by DGIM to $(1 \pm \epsilon)$-approximate the count of 1-bits in window $W$ is $O\left(\frac{1}{\epsilon} \log^2 W\right)$ bits.
  3. **(c)** Prove the continual observation lower bound of Dwork et al. (2010): under differential privacy or adversarial auditing, maintaining counts under continuous sliding window observation requires an additive error of $\Omega(\log W)$, matching the DGIM binary decomposition tree depth.

<details>
<summary><strong>Hint for Exercise 15</strong></summary>
The number of distinct bucket sizes is at most $\lfloor \log_2 W \rfloor + 1$. With at most $k$ buckets of each size, the total number of buckets is $O(k \log W) = O(\frac{1}{\epsilon} \log W)$. Each bucket stores a timestamp modulo $2W$, which takes $O(\log W)$ bits. Multiplying gives $O(\frac{1}{\epsilon} \log^2 W)$ bits.
</details>

---
