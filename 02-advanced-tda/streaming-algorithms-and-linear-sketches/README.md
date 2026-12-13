# Streaming Algorithms, Frequency Moments, and Linear Sketches

> **Stage 02 — Advanced Algorithm Design & Analysis (`02-advanced-tda/`)**  
> **Prerequisites**: [Discrete Probability & Concentration Inequalities (`00-prerequisites/probability-and-linear-algebra/`)](../../00-prerequisites/mathematical-foundations/README.md), [Randomized Algorithms & Universal Hashing (`01-core-tda/randomized-algorithms/`)](../../01-core-tda/randomized-algorithms/README.md), [Divide & Conquer (`01-core-tda/divide-and-conquer/`)](../../01-core-tda/divide-and-conquer/README.md).

---

## 1. Classical Paradigm Extended

In classical randomized algorithms ([`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/README.md)), the **Word RAM model** assumes random-access memory of size $\Omega(n + m)$ capable of storing the entire input dataset—whether through Carter–Wegman universal hash tables ($O(n)$ words), balanced search trees, or explicit frequency arrays $x \in \mathbb{Z}^n$.

**Streaming Algorithms and Linear Sketching** extend randomized hashing to the **Sublinear-Space Data Stream Model**, where an input sequence $\sigma = \langle (i_1, \Delta_1), (i_2, \Delta_2), \dots, (i_m, \Delta_m) \rangle$ updates an underlying high-dimensional frequency vector $x \in \mathbb{R}^n$ (initialized to $\mathbf{0}$) via coordinate updates:
$$x_{i_t} \leftarrow x_{i_t} + \Delta_t$$
under two stringent resource constraints:
1. **Single-Pass Sequential Access**: Each stream token $(i_t, \Delta_t)$ is inspected once and discarded forever unless explicitly compressed into working memory.
2. **Polylogarithmic / Sublinear Working Space**: The total memory is restricted to $S(n, m) = o(\min(n, m))$ bits—ideally $O(\epsilon^{-2} \log n \log(1/\delta))$ bits—far too small to store either the universe $[n]$ or the stream history of length $m$.

Initiated by **Morris (1978)**, **Flajolet & Martin (1985)**, and formalized in the Gödel Prize-winning paper of **Alon, Matias & Szegedy (*STOC* 1996 / *JCSS* 1999)**, modern streaming theory replaces explicit state tables with **random linear projections** $s = \Pi x \in \mathbb{R}^d$ ($d \ll n$) generated on-the-fly using $k$-wise independent polynomial hash families.

```mermaid
flowchart TD
    A["Carter-Wegman Universal Hashing (1979)<br/>Explicit O(n)-Space Tables"] --> B["Morris Approximate Counter (1978)<br/>O(log log m) Bits"]
    A --> C["Flajolet-Martin (1985) & HyperLogLog (2007)<br/>F0 Distinct Elements Estimation"]
    A --> D["Alon-Matias-Szegedy (1996/1999)<br/>4-Wise Independent F2 Tug-of-War Sketch"]
    D --> E["Count-Sketch (2002) & Count-Min Sketch (2005)<br/>Point Queries & Heavy Hitters"]
    D --> F["Indyk p-Stable Sketches (2000) & Sparse JL (2014)<br/>General Turnstile Norm Embeddings"]
    D --> G["Multiparty NIH Information Complexity LB<br/>Bar-Yossef, Jayram, Kumar & Sivakumar (2004)"]
    F --> H["Adversarially Robust Streaming<br/>Ben-Eliezer et al. (2020) & Hassidim et al. (2020)"]
```

---

## 2. Why the Classical Approach Is Insufficient

### 2.1 The $\Omega(n)$ Deterministic & Exact Barrier
Suppose we wish to compute basic statistics of $x \in \mathbb{Z}_{\ge 0}^n$, such as the number of distinct elements $F_0 = |\{i \in [n] : x_i \ne 0\}|$ or the Euclidean energy $F_2 = \sum_{i=1}^n x_i^2$.
- **Theorem (Alon, Matias & Szegedy, 1999)**: *Any deterministic one-pass streaming algorithm that approximates $F_k$ within a constant factor (for any $k \ge 0$, $k \ne 1$), or any randomized algorithm that computes $F_k$ **exactly** with probability $\ge 2/3$, requires $\Omega(n)$ bits of space.*
- **Proof Intuition (Pigeonhole / Communication Bottleneck)**: If an algorithm is deterministic and uses $S < n / 2$ bits of memory, two distinct subsets $A \ne B \subseteq [n]$ of size $n/4$ must map to the exact same memory state after the first half of the stream. In the second half of the stream, feeding the complement or repetition of $A$ changes $F_0$ and $F_2$ by a constant factor depending on whether the first half was $A$ or $B$, forcing the deterministic algorithm to err. Thus, **both approximation ($1 \pm \epsilon$) and randomization (bounded error $\delta$) are simultaneously mandatory** to achieve sublinear space.

### 2.2 Failure of Naive Sampling Under Deletions (Turnstile Streams)
In a **Turnstile Stream**, updates $\Delta_t \in \mathbb{Z}$ can be both positive (insertions) and negative (deletions).
- If an algorithm merely maintains a random sample of observed items (e.g., Vitter's Reservoir Sampling [1985] or Misra–Gries counters [1982]), an adversary can insert $M$ copies of item $i$ during the first half of the stream (saturating the sample) and then issue $M$ deletions $(i, -1)$ in the second half.
- Once $x_i$ drops back to $0$, the sample is completely empty and retains **zero information** about the remaining non-zero coordinates of $x$! Handling deletions requires **Linear Sketches** $s = \Pi x$, where $\Pi(x + \Delta_t e_{i_t}) = \Pi x + \Delta_t \Pi e_{i_t}$ seamlessly cancels deleted mass by linearity.

---

## 3. New Mathematical Concepts Introduced

### 3.1 Hierarchy of Streaming Models
Let $x^{(t)} = \sum_{\tau=1}^t \Delta_\tau e_{i_\tau} \in \mathbb{R}^n$ denote the state of the frequency vector after $t$ stream updates:
1. **Cash-Register (Insert-Only) Model**: $\Delta_t > 0$ for all $t$ (typically $\Delta_t = 1$). Coordinates grow monotonically: $x^{(t)} \ge x^{(t-1)} \ge \mathbf{0}$.
2. **Strict Turnstile Model**: $\Delta_t \in \mathbb{Z}$ may be positive or negative, with the promise that $x^{(t)}_i \ge 0$ for all $i \in [n]$ at every step $t$ (cannot delete an item that is not currently present).
3. **General Turnstile Model**: $\Delta_t \in \mathbb{R}$ is arbitrary, and $x^{(t)} \in \mathbb{R}^n$ may have positive, zero, or negative coordinates.

### 3.2 The Frequency Moments $F_k$
For $k \ge 0$, the **$k$-th Frequency Moment** of $x \in \mathbb{R}^n$ is defined as:
$$F_k(x) = \|x\|_k^k = \sum_{i=1}^n |x_i|^k$$
- **$F_0(x) = \sum_{i=1}^n |x_i|^0 = |\{i \in [n] : x_i \ne 0\}|$** (under $0^0 := 0$): Number of distinct elements (support size $\|x\|_0$).
- **$F_1(x) = \sum_{i=1}^n |x_i| = \|x\|_1$**: Total frequency mass (trivial in Cash-Register / Strict Turnstile via a single $O(\log m)$-bit counter, but non-trivial in General Turnstile!).
- **$F_2(x) = \sum_{i=1}^n x_i^2 = \|x\|_2^2$**: Self-join size, Gini homogeneity index, and Euclidean norm squared.
- **$F_\infty(x) = \lim_{k \to \infty} F_k(x)^{1/k} = \max_{1 \le i \le n} |x_i| = \|x\|_\infty$**: Maximum frequency (the Heavy Hitter peak).

### 3.3 $k$-Wise Independent Hash Families & Median-of-Means
A family of hash functions $\mathcal{H} = \{h : [n] \to \Sigma\}$ is **$k$-wise independent** if for any $k$ distinct keys $i_1 < i_2 < \dots < i_k \in [n]$ and any $y_1, \dots, y_k \in \Sigma$, a uniformly chosen $h \sim \mathcal{H}$ satisfies:
$$\Pr_{h \sim \mathcal{H}}\left[\bigwedge_{r=1}^k (h(i_r) = y_r)\right] = \frac{1}{|\Sigma|^k}$$
- **Explicit Polynomial Construction (Carter & Wegman, 1979)**: Let $p \ge n$ be a prime. Choosing $a_0, a_1, \dots, a_{k-1} \sim \text{Unif}(\mathbb{F}_p)$ independently and setting:
  $$h_{\mathbf{a}}(i) = \sum_{r=0}^{k-1} a_r i^r \bmod p$$
  yields an exact $k$-wise independent family over $\mathbb{F}_p$ (by invertibility of the $k \times k$ Vandermonde matrix over $\mathbb{F}_p$) that requires only **$k \lceil \log_2 p \rceil = O(k \log n)$ bits** of storage!

### 3.4 Exact Modular Sketch Normalization over $\mathbb{F}_p$
Suppose $x \in \mathbb{Z}^n$ is maintained in a turnstile stream and we wish to test or estimate the number of coordinates satisfying $x_i \not\equiv 0 \pmod p$ for a prime $p \ge 2$ using a linear sketch over the finite field $\mathbb{F}_p$.
- Let $r = (r_1, \dots, r_n) \sim \text{Unif}(\mathbb{F}_p^n)$ and maintain the scalar linear sketch $Z = \langle r, x \rangle \bmod p = \left(\sum_{i=1}^n r_i x_i\right) \bmod p$.
- **Exact Distribution Lemma**:
  - If $x \equiv \mathbf{0} \pmod p$ (i.e., $x_i \equiv 0 \pmod p$ for all $i \in [n]$), then $Z = 0$ with probability $1$.
  - If $x \not\equiv \mathbf{0} \pmod p$, there exists at least one coordinate $i^* \in [n]$ such that $x_{i^*} \not\equiv 0 \pmod p$. Since $\mathbb{F}_p$ is a field, $x_{i^*}$ has a unique multiplicative inverse $x_{i^*}^{-1} \bmod p$. Conditioning on all other coordinates $\{r_j\}_{j \ne i^*}$, as $r_{i^*}$ ranges uniformly over $\mathbb{F}_p$, the sum $Z = r_{i^*} x_{i^*} + \sum_{j \ne i^*} r_j x_j \bmod p$ is **uniformly distributed over $\mathbb{F}_p$**!
  - Consequently:
    $$\Pr_{r \sim \text{Unif}(\mathbb{F}_p^n)}[Z \ne 0] = 1 - \frac{1}{p} = \frac{p - 1}{p}$$
- Notice that $\frac{p-1}{p} = \frac{1}{2}$ **if and only if $p = 2$**; for every odd prime $p \ge 3$, $\Pr[Z \ne 0] = \frac{p-1}{p} \ne \frac{1}{2}$. Therefore, the unique **unbiased indicator estimator** for $\mathbf{1}[x \not\equiv \mathbf{0} \pmod p]$ is:
  $$\widehat{I}_p(Z) = \frac{p}{p - 1} \cdot \mathbf{1}\big[\langle r, x \rangle \not\equiv 0 \pmod p\big]$$
  which satisfies $\mathbb{E}[\widehat{I}_p(Z)] = 0$ when $x \equiv \mathbf{0} \pmod p$ and $\mathbb{E}[\widehat{I}_p(Z)] = \frac{p}{p-1} \cdot \frac{p-1}{p} = 1$ when $x \not\equiv \mathbf{0} \pmod p$.

---

## 4. What the Advanced Technique Does & Formal Proofs

### 4.1 Morris's Approximate Counter ($O(\log \log m)$ Bits)
To count $m$ events in a single register, exact counting requires $\lceil \log_2(m + 1) \rceil$ bits. **Robert Morris (*Commun. ACM* 1978)** showed how to maintain a counter $X$ using only $O(\log \log m)$ bits:
1. Initialize $X \leftarrow 0$.
2. Upon each event increment (`Increment()`), flip a biased coin that lands Heads with probability $2^{-X}$:
   $$X \leftarrow \begin{cases} X + 1 & \text{with probability } 2^{-X} \\ X & \text{with probability } 1 - 2^{-X} \end{cases}$$
3. Output the unbiased estimate $\widehat{m} = 2^X - 1$.

#### Theorem 4.1 (Expectation & Variance of Morris's Counter)
*After $m$ increments, Morris's estimator $\widehat{m} = 2^{X_m} - 1$ satisfies:*
$$\mathbb{E}[2^{X_m} - 1] = m \quad \text{and} \quad \text{Var}(2^{X_m} - 1) = \frac{m(m - 1)}{2}$$

**Proof by Induction on $m$**:
1. **Unbiasedness ($\mathbb{E}[2^{X_m}] = m + 1$)**:
   - *Base Case ($m = 0$)*: $X_0 = 0 \implies \mathbb{E}[2^{X_0}] = 2^0 = 1 = 0 + 1$.
   - *Inductive Step*: Conditioned on $X_m = k$, $X_{m+1} = k + 1$ with probability $2^{-k}$ and $X_{m+1} = k$ with probability $1 - 2^{-k}$. Thus:
     $$\mathbb{E}\left[2^{X_{m+1}} \mid X_m\right] = 2^{X_m + 1} \cdot 2^{-X_m} + 2^{X_m} \cdot (1 - 2^{-X_m}) = 2 + 2^{X_m} - 1 = 2^{X_m} + 1$$
     Taking unconditional expectations and applying the inductive hypothesis gives $\mathbb{E}[2^{X_{m+1}}] = \mathbb{E}[2^{X_m}] + 1 = (m + 1) + 1 = m + 2$, so $\mathbb{E}[2^{X_m} - 1] = m$.
2. **Second Moment ($\mathbb{E}[2^{2 X_m}] = \frac{3}{2}m^2 + \frac{3}{2}m + 1$)**:
   - Conditioned on $X_m$:
     $$\mathbb{E}\left[2^{2 X_{m+1}} \mid X_m\right] = 2^{2(X_m + 1)} \cdot 2^{-X_m} + 2^{2 X_m} \cdot (1 - 2^{-X_m}) = 4 \cdot 2^{X_m} + 2^{2 X_m} - 2^{X_m} = 2^{2 X_m} + 3 \cdot 2^{X_m}$$
   - Taking expectations and using $\mathbb{E}[2^{X_m}] = m + 1$:
     $$\mathbb{E}[2^{2 X_{m+1}}] = \mathbb{E}[2^{2 X_m}] + 3(m + 1) = 1 + \sum_{t=0}^{m} 3(t + 1) = 1 + \frac{3(m+1)(m+2)}{2}$$
   - Therefore, for $m$:
     $$\text{Var}(2^{X_m} - 1) = \text{Var}(2^{X_m}) = \mathbb{E}[2^{2 X_m}] - (\mathbb{E}[2^{X_m}])^2 = \left(1 + \frac{3m(m+1)}{2}\right) - (m + 1)^2 = \frac{m(m - 1)}{2} \quad \blacksquare$$

By averaging $s = \lceil \epsilon^{-2} \rceil$ independent Morris counters (or changing the base from $2$ to $1 + a$ with $a = \Theta(\epsilon^2)$, as analyzed by **Flajolet [1985]** and **Nelson & Yu [*PODS* 2022]**), we obtain a $(1 \pm \epsilon)$-approximation in $O(\log \log m + \log(1/\epsilon) + \log \log(1/\delta))$ bits.

---

### 4.2 Alon–Matias–Szegedy (AMS) Tug-of-War Sketch for $F_2$
To estimate $F_2(x) = \sum_{i=1}^n x_i^2$ in a general turnstile stream:
1. Draw a 4-wise independent Rademacher hash function $\xi : [n] \to \{-1, +1\}$ (where $\Pr[\xi(i) = +1] = \Pr[\xi(i) = -1] = 1/2$).
2. Maintain the single linear counter:
   $$Y = \sum_{i=1}^n \xi(i) x_i$$
   (Upon update $(i_t, \Delta_t)$, execute $Y \leftarrow Y + \Delta_t \xi(i_t)$).
3. Output the elementary estimator $Z = Y^2$.

#### Theorem 4.2 (Alon, Matias & Szegedy, JCSS 1999)
*If $\{\xi(i)\}_{i=1}^n \in \{-1, +1\}^n$ are 4-wise independent symmetric Rademacher random variables, then $Z = Y^2$ satisfies:*
$$\mathbb{E}[Z] = F_2(x) = \sum_{i=1}^n x_i^2 \quad \text{and} \quad \text{Var}(Z) = 2 \sum_{1 \le i \ne j \le n} x_i^2 x_j^2 \le 2 (F_2(x))^2$$
*Consequently, using Median-of-Means over $k_2 = \lceil 8 \ln(1/\delta) \rceil$ groups of $k_1 = \lceil 8 / \epsilon^2 \rceil$ independent averages yields a $(1 \pm \epsilon)$-approximation of $F_2(x)$ with probability $\ge 1 - \delta$ using $O(\epsilon^{-2} \log(1/\delta) (\log n + \log M))$ bits of space.*

**Complete Proof**:
1. **Unbiasedness (Requires Only 2-Wise Independence)**:
   Since $\xi(i)^2 = (\pm 1)^2 = 1$ deterministically and $\mathbb{E}[\xi(i)\xi(j)] = \mathbb{E}[\xi(i)]\mathbb{E}[\xi(j)] = 0$ for $i \ne j$ by 2-wise independence:
   $$\mathbb{E}[Z] = \mathbb{E}\left[\left(\sum_{i=1}^n \xi(i) x_i\right)^2\right] = \sum_{i=1}^n x_i^2 \mathbb{E}[\xi(i)^2] + \sum_{i \ne j} x_i x_j \mathbb{E}[\xi(i)\xi(j)] = \sum_{i=1}^n x_i^2 = F_2(x)$$
2. **Fourth Moment & Variance (Requires 4-Wise Independence)**:
   Expand $Z^2 = Y^4$:
   $$\mathbb{E}[Z^2] = \mathbb{E}[Y^4] = \sum_{i, j, k, l \in [n]} x_i x_j x_k x_l \, \mathbb{E}[\xi(i)\xi(j)\xi(k)\xi(l)]$$
   Because any subset of at most 4 distinct coordinates of $\xi$ is mutually independent and has mean zero, $\mathbb{E}[\xi(i)\xi(j)\xi(k)\xi(l)] = 0$ whenever any index appears with an odd exponent ($1$ or $3$). The non-zero terms partition into two cases:
   - **All 4 indices equal ($i = j = k = l$)**: Contributes $\sum_{i=1}^n x_i^4 \mathbb{E}[\xi(i)^4] = \sum_{i=1}^n x_i^4$.
   - **Two distinct pairs of equal indices ($i=j \ne k=l$, or $i=k \ne j=l$, or $i=l \ne j=k$)**: There are $\frac{1}{2}\binom{4}{2} = 3$ ways to pair the 4 positions into two unordered pairs, contributing $3 \sum_{i \ne j} x_i^2 x_j^2 \mathbb{E}[\xi(i)^2 \xi(j)^2] = 3 \sum_{i \ne j} x_i^2 x_j^2$.
   Therefore:
   $$\mathbb{E}[Z^2] = \sum_{i=1}^n x_i^4 + 3 \sum_{i \ne j} x_i^2 x_j^2$$
   Subtracting $(\mathbb{E}[Z])^2 = \left(\sum_{i=1}^n x_i^2\right)^2 = \sum_{i=1}^n x_i^4 + \sum_{i \ne j} x_i^2 x_j^2$ gives:
   $$\text{Var}(Z) = \mathbb{E}[Z^2] - (\mathbb{E}[Z])^2 = 2 \sum_{i \ne j} x_i^2 x_j^2 \le 2 \left(\sum_{i=1}^n x_i^2\right)^2 = 2 (F_2(x))^2$$
3. **Median-of-Means Amplification**:
   - Let $\bar{Z}_g = \frac{1}{k_1} \sum_{r=1}^{k_1} Z_{g, r}$ for $k_1 = \lceil 8 / \epsilon^2 \rceil$. Then $\mathbb{E}[\bar{Z}_g] = F_2(x)$ and $\text{Var}(\bar{Z}_g) \le \frac{2 F_2(x)^2}{k_1} \le \frac{\epsilon^2 F_2(x)^2}{4}$.
   - By Chebyshev's Inequality:
     $$\Pr\left[|\bar{Z}_g - F_2(x)| > \epsilon F_2(x)\right] \le \frac{\text{Var}(\bar{Z}_g)}{\epsilon^2 F_2(x)^2} \le \frac{1}{4}$$
   - Taking the median $\widehat{F}_2 = \text{median}(\bar{Z}_1, \dots, \bar{Z}_{k_2})$ over $k_2 = \lceil 8 \ln(1/\delta) \rceil$ independent group means, the median falls outside $(1 \pm \epsilon)F_2(x)$ only if at least $k_2 / 2$ groups fail. By Hoeffding's Inequality on $\text{Binomial}(k_2, 1/4)$, the failure probability is at most $\exp(-2 k_2 (1/2 - 1/4)^2) = \exp(-k_2 / 8) \le \delta$. $\blacksquare$

---

### 4.3 Point Queries & Heavy Hitters: Count-Min Sketch vs. Count-Sketch

#### Count-Min Sketch (Cormode & Muthukrishnan, J. Algorithms 2005)
Maintains a $d \times w$ array of counters $C[1 \dots d, 1 \dots w]$ with $w = \lceil e / \epsilon \rceil$ and $d = \lceil \ln(1/\delta) \rceil$, using $d$ independent pairwise-independent hash functions $h_1, \dots, h_d : [n] \to [w]$.
- **Update $(i, \Delta)$**: For each $r \in [d]$, $C[r, h_r(i)] \leftarrow C[r, h_r(i)] + \Delta$.
- **Query $\widehat{x}_i$ (in Strict Turnstile / Cash-Register where $x \ge \mathbf{0}$)**:
  $$\widehat{x}_i^{\text{CM}} = \min_{1 \le r \le d} C[r, h_r(i)]$$
- **$\ell_1$ Error Guarantee**: In row $r$, $C[r, h_r(i)] = x_i + \sum_{j \ne i} x_j \mathbf{1}[h_r(j) = h_r(i)] \ge x_i$ (one-sided overestimation error). The expected collision noise is $\sum_{j \ne i} x_j \frac{1}{w} \le \frac{\epsilon}{e} \|x\|_1$. By Markov's inequality, $\Pr[C[r, h_r(i)] - x_i > \epsilon \|x\|_1] \le \frac{1}{e}$. Across $d = \lceil \ln(1/\delta) \rceil$ independent rows:
  $$\Pr\left[x_i \le \widehat{x}_i^{\text{CM}} \le x_i + \epsilon \|x\|_1\right] \ge 1 - \left(\frac{1}{e}\right)^d \ge 1 - \delta$$

#### Count-Sketch (Charikar, Chen & Farach-Colton, ICALP 2002 / TCS 2004)
Augments each row $r \in [d]$ with an independent pairwise-independent Rademacher sign hash $s_r : [n] \to \{-1, +1\}$, setting $w = \lceil 3 / \epsilon^2 \rceil$ and $d = \lceil 8 \ln(1/\delta) \rceil$.
- **Update $(i, \Delta)$**: For each $r \in [d]$, $C[r, h_r(i)] \leftarrow C[r, h_r(i)] + \Delta \cdot s_r(i)$.
- **Query $\widehat{x}_i$ (General Turnstile $x \in \mathbb{R}^n$)**:
  $$\widehat{x}_i^{\text{CS}} = \text{median}_{1 \le r \le d} \big(s_r(i) \cdot C[r, h_r(i)]\big)$$
- **$\ell_2$ Error Guarantee**: In row $r$, let $Y_r = s_r(i) C[r, h_r(i)] = x_i + \sum_{j \ne i} x_j s_r(i) s_r(j) \mathbf{1}[h_r(j) = h_r(i)]$. Since $\mathbb{E}[s_r(i)s_r(j)] = 0$ for $j \ne i$, $\mathbb{E}[Y_r] = x_i$ and:
  $$\text{Var}(Y_r) = \sum_{j \ne i} x_j^2 \Pr[h_r(j) = h_r(i)] = \frac{\sum_{j \ne i} x_j^2}{w} \le \frac{\|x\|_2^2}{w} \le \frac{\epsilon^2 \|x\|_2^2}{3}$$
  By Chebyshev's inequality, $\Pr[|Y_r - x_i| > \epsilon \|x\|_2] \le 1/3$, and taking the median over $d = \lceil 8 \ln(1/\delta) \rceil$ rows yields $|\widehat{x}_i^{\text{CS}} - x_i| \le \epsilon \|x\|_2$ (and in fact $\le \epsilon \|x_{-k}\|_2$ where $x_{-k}$ zeros out the $k$ heaviest coordinates when $w = \Theta(k / \epsilon^2)$) with probability $\ge 1 - \delta$! Because $\|x\|_2 \le \|x\|_1$ (and $\|x\|_2 \ll \|x\|_1$ on flat or heavy-tailed vectors), Count-Sketch provides a strictly stronger norm guarantee at the cost of $O(\epsilon^{-2})$ vs. $O(\epsilon^{-1})$ width.

---

### 4.4 The $\Omega(n^{1 - 2/k})$ Space Lower Bound for $F_k$ ($k > 2$): Why $t = \Theta(n^{1/k})$ Players Are Mandatory
For $k \le 2$, $F_k$ admits polylogarithmic-space streaming algorithms (Alon, Matias & Szegedy 1999 for $F_2$; Indyk *FOCS* 2000 via $p$-stable distributions for $0 < k \le 2$). At $k = 2$, a phase transition occurs: for any $k > 2$, polynomial space $\Omega(n^{1 - 2/k})$ is required (**Bar-Yossef, Jayram, Kumar & Sivakumar, *STOC* 2002 / *JCSS* 2004**; matched up to polylog factors by Indyk & Woodruff, *STOC* 2005).

> [!WARNING]
> **Why 2-Party Set Disjointness Fails to Separate $F_k$ for $k > 2$**:
> A frequent error in informal expositions attempts to prove the $\Omega(n^{1-2/k})$ lower bound using **2-party Set Disjointness** ($\text{DISJ}_{n, 2}$), where Alice holds $A \subseteq [n]$ and Bob holds $B \subseteq [n]$.
> - In 2-party Set Disjointness, each coordinate of $x = \mathbf{1}_A + \mathbf{1}_B$ lies in $\{0, 1, 2\}$.
> - In a NO instance ($A \cap B = \emptyset$), up to $\Theta(n)$ coordinates have value $1$, so $F_k(x) = \Theta(n)$.
> - In a YES instance with a single intersecting coordinate ($|A \cap B| = 1$), that single coordinate changes from $1$ to $2$, increasing $F_k(x)$ by only $2^k - 2 = O(1)$!
> - Because $2^k - 2 = O(1) \ll \epsilon n$ for constant $\epsilon > 0$, a $(1 \pm \epsilon)$-approximation of $F_k(x)$ **cannot distinguish** $F_k(x) = \Theta(n)$ from $F_k(x) = \Theta(n) + 2^k - 2$!
> - To make a single intersecting coordinate jump out against $\Theta(n)$ disjoint $1$'s, the intersecting coordinate must have frequency **$t = \Theta(n^{1/k})$** so that $t^k = \Theta(n)$! This is the exact mathematical reason **Bar-Yossef, Jayram, Kumar & Sivakumar (2004)** introduced the **$t$-Party Number-in-Hand (NIH) Multiparty Disjointness** problem $\text{DISJ}_{n, t}$.

#### Theorem 4.3 (Bar-Yossef, Jayram, Kumar & Sivakumar, JCSS 2004)
*For every fixed $k > 2$, any randomized one-pass streaming algorithm that approximates $F_k(x)$ within a constant factor (e.g., $\epsilon = 1/3$) with probability at least $2/3$ requires $\Omega(n^{1 - 2/k})$ bits of space.*

**Proof via $t$-Party Number-in-Hand Disjointness ($\text{DISJ}_{n, t}$)**:
1. **Definition of $\text{DISJ}_{n, t}$**:
   There are $t$ players $P_1, P_2, \dots, P_t$ in the **Number-in-Hand (NIH)** one-way blackboard model. Player $P_r$ holds a private subset $S_r \subseteq [n]$ (equivalently, a vector $X^{(r)} \in \{0, 1\}^n$), and the inputs are promised to satisfy one of two cases:
   - **NO (Pairwise Disjoint)**: For all $1 \le r < s \le t$, $S_r \cap S_s = \emptyset$. Thus every coordinate $i \in [n]$ appears in at most **one** player's set: $x_i = \sum_{r=1}^t X^{(r)}_i \in \{0, 1\}$.
   - **YES (Unique $t$-Way Intersection)**: There exists a unique coordinate $i^* \in [n]$ such that $i^* \in \bigcap_{r=1}^t S_r$ (so $x_{i^*} = t$), while on $[n] \setminus \{i^*\}$, the sets $S_r \setminus \{i^*\}$ are pairwise disjoint ($x_i \in \{0, 1\}$ for all $i \ne i^*$).
2. **Choosing the Number of Players $t = \Theta(n^{1/k})$**:
   Set $t = \lceil (2n)^{1/k} \rceil = \Theta(n^{1/k})$. Consider the combined frequency vector $x = \sum_{r=1}^t X^{(r)} \in \{0, 1, t\}^n$:
   - In a **NO** instance, $x_i \in \{0, 1\}$ for all $i \in [n]$, so:
     $$F_k(x) = \sum_{i=1}^n x_i^k \le n \cdot 1^k = n$$
   - In a **YES** instance, coordinate $i^*$ has $x_{i^*} = t$, contributing $t^k$ by itself:
     $$F_k(x) \ge x_{i^*}^k = t^k \ge 2n$$
   Thus, there is a multiplicative factor-of-$2$ gap between NO instances ($F_k(x) \le n$) and YES instances ($F_k(x) \ge 2n$)!
3. **Reduction from One-Way $\text{DISJ}_{n, t}$ to Streaming $F_k$**:
   Suppose $\mathcal{A}$ is a streaming algorithm using $S$ bits of space that approximates $F_k$ within factor $1 \pm 1/4$ ($3/4 \cdot F_k \le \widehat{F}_k \le 5/4 \cdot F_k$).
   - Player $P_1$ runs $\mathcal{A}$ on the elements of $S_1$ and posts the $S$-bit memory state of $\mathcal{A}$ on the blackboard (or sends it to $P_2$).
   - Each subsequent player $P_r$ ($r = 2, \dots, t$) initializes $\mathcal{A}$ from $P_{r-1}$'s $S$-bit message, feeds $S_r$ into $\mathcal{A}$, and forwards the new $S$-bit state to $P_{r+1}$.
   - Finally, $P_t$ outputs YES if $\widehat{F}_k \ge \frac{3}{2}n$ and NO otherwise.
   - Total communication across all $t - 1$ messages is at most $(t - 1) S \le t S$ bits (and in the blackboard / information complexity reduction, a single message is $S$ bits).
4. **Direct-Sum Information Complexity of $\text{DISJ}_{n, t}$**:
   Bar-Yossef, Jayram, Kumar & Sivakumar (*JCSS* 2004; tightened to the simultaneous/one-way bound by Chakrabarti, Khot & Sun, *CCC* 2003 and Gronemeier 2009) proved via Hellinger distance and direct-sum conditional mutual information that solving $\text{DISJ}_{n, t}$ requires total communication $\Omega(n / t)$ bits across the $t$ players, meaning at least one player must transmit a message of size:
   $$S \ge \Omega\left(\frac{n}{t^2}\right) = \Omega\left(\frac{n}{(n^{1/k})^2}\right) = \Omega\left(n^{1 - 2/k}\right) \text{ bits} \quad \blacksquare$$

---

## 5. Assumptions Required

| Sketch / Algorithm | Stream Model | Hash Independence Required | Adversary Model |
| :--- | :--- | :--- | :--- |
| **Morris Counter (1978)** | Cash-Register ($\Delta_t = +1$) | Independent coin flips per increment | Oblivious / Static |
| **Flajolet–Martin (1985) / HyperLogLog (2007)** | Cash-Register ($\Delta_t > 0$) | Pairwise / Idealized uniform hash | Oblivious Adversary |
| **Misra–Gries Heavy Hitters (1982)** | Cash-Register ($\Delta_t > 0$) | **Deterministic** (Zero randomness) | Adaptive / Worst-Case |
| **Count-Min Sketch (Cormode–Muthukrishnan 2005)** | Strict Turnstile ($x^{(t)} \ge \mathbf{0}$) | **2-wise independent** per row | Oblivious Adversary |
| **Count-Sketch (Charikar et al. 2002)** | General Turnstile ($x^{(t)} \in \mathbb{R}^n$) | **2-wise independent** bucket & sign hashes | Oblivious Adversary |
| **AMS $F_2$ Sketch (Alon–Matias–Szegedy 1999)** | General Turnstile ($x^{(t)} \in \mathbb{R}^n$) | **4-wise independent** Rademacher $\xi_i \in \{\pm 1\}$ | Oblivious Adversary |
| **DP-Robust SketchWrapper (Hassidim et al. 2020)** | Turnstile / Continual Release | Internal sketch + Differential Privacy noise | **Adaptive Adversary** |

---

## 6. Complexity Guarantees

| Problem & Algorithm | Space Complexity (Bits) | Update Time | Query Time | Approximation / Error Guarantee |
| :--- | :--- | :--- | :--- | :--- |
| **Approximate Counting (Morris / Nelson–Yu 2022)** | $O(\log \log m + \log(1/\epsilon) + \log \log(1/\delta))$ | $O(1)$ | $O(1)$ | $(1 \pm \epsilon) m$ |
| **$F_0$ Distinct Elements (Kane, Nelson & Woodruff 2010)** | $O(\epsilon^{-2} + \log n)$ | $O(1)$ | $O(1)$ | $(1 \pm \epsilon) F_0$ (Optimal!) |
| **$F_2$ Frequency Moment (AMS Sketch 1999)** | $O(\epsilon^{-2} \log(1/\delta) (\log n + \log M))$ | $O(\epsilon^{-2} \log(1/\delta))$ | $O(\epsilon^{-2} \log(1/\delta))$ | $(1 \pm \epsilon) F_2$ |
| **$F_2$ via Fast-AMS / Count-Sketch** | $O(\epsilon^{-2} \log(1/\delta) (\log n + \log M))$ | $O(\log(1/\delta))$ | $O(\epsilon^{-2} \log(1/\delta))$ | $(1 \pm \epsilon) F_2$ |
| **$F_k$ for $k > 2$ (Indyk–Woodruff STOC 2005)** | $\tilde{O}(\epsilon^{-2} n^{1 - 2/k})$ | $\tilde{O}(1)$ | $\tilde{O}(n^{1 - 2/k})$ | $(1 \pm \epsilon) F_k$ |
| **Deterministic $\ell_1$ Heavy Hitters (Misra–Gries 1982)** | $O(\epsilon^{-1} (\log n + \log m))$ | $O(1)$ amortized | $O(1)$ | $x_i - \epsilon \lVert x \rVert_1 \le \hat{x}_i \le x_i$ |
| **Count-Min Point Query (Cormode–Muthukrishnan 2005)** | $O(\epsilon^{-1} \log(1/\delta) (\log n + \log M))$ | $O(\log(1/\delta))$ | $O(\log(1/\delta))$ | $x_i \le \hat{x}_i \le x_i + \epsilon \lVert x \rVert_1$ |
| **Count-Sketch Point Query (Charikar et al. 2002)** | $O(\epsilon^{-2} \log(1/\delta) (\log n + \log M))$ | $O(\log(1/\delta))$ | $O(\log(1/\delta))$ | $\lvert \hat{x}_i - x_i \rvert \le \epsilon \lVert x_{-k} \rVert_2$ |

---

## 7. Limitations

1. **Catastrophic Failure of Linear Sketches Against Adaptive Adversaries (Hardt & Woodruff, STOC 2013)**:
   Every linear sketch compresses $x \in \mathbb{R}^n$ into $s = \Pi x \in \mathbb{R}^m$ with $m \ll n$. By the Rank-Nullity Theorem, $\dim(\ker(\Pi)) \ge n - m > 0$. **Hardt & Woodruff (*STOC* 2013)** proved that no linear sketch of dimension $m = o(n)$ can approximate the $\ell_p$ norm within ANY polynomial factor against an **adaptive adversary** who observes the algorithm's intermediate outputs and chooses future stream updates to progressively project $x$ into $\ker(\Pi)$ in $O(m)$ adaptive queries.
2. **Inability to Approximate Tail Moments ($k > 2$) in Polylogarithmic Space**:
   Unlike $F_0, F_1, F_2$, higher moments $F_3, F_4, \dots$ and $F_\infty$ cannot be compressed into polylogarithmic space; $F_3$ requires $\Omega(n^{1/3})$ bits, $F_4$ requires $\Omega(\sqrt{n})$ bits, and $F_\infty$ requires $\Omega(n)$ bits.
3. **Count-Min Bias on Heavy-Tailed or Negative Vectors**:
   Count-Min Sketch fails if coordinates can be negative with large cancelarions (General Turnstile), and its error scales with $\epsilon \|x\|_1$, which can be $\sqrt{n}$ times larger than the $\epsilon \|x\|_2$ guarantee of Count-Sketch on flat signals.

---

## 8. Known Lower Bounds

| Streaming Problem | Unconditional Space Lower Bound (Bits) | Communication / Information Technique & Primary Reference |
| :--- | :--- | :--- |
| **Deterministic $F_k$ ($k \ne 1$) or Exact Randomized $F_k$** | $\Omega(n)$ | Pigeonhole / Equality $\text{EQ}_n$ (Alon, Matias & Szegedy, *JCSS* 1999) |
| **Randomized $(1 \pm \epsilon)$-$F_0$ Distinct Elements** | $\Omega(\epsilon^{-2} + \log n)$ | Gap-Hamming $\text{GHD}$ + Indexing $\text{INDEX}_n$ (Indyk & Woodruff, *FOCS* 2003; Woodruff, *SODA* 2004) |
| **Randomized $(1 \pm \epsilon)$-$F_k$ for $0 \le k \le 2$** | $\Omega(\epsilon^{-2} \log(m M) + \log n)$ | Gap-Hamming Distance $\text{GHD}_{1/\epsilon^2}$ (Woodruff, *SODA* 2004; Chakrabarti, Cormode & McGregor, *STOC* 2008) |
| **Randomized $(1 \pm \epsilon)$-$F_k$ for $k > 2$** | $\Omega(n^{1 - 2/k} / \epsilon^{2/k})$ | $t$-Party NIH Multiparty Disjointness $\text{DISJ}_{n, t}$ with $t = \Theta(n^{1/k})$ (Bar-Yossef, Jayram, Kumar & Sivakumar, *JCSS* 2004; Chakrabarti, Khot & Sun, *CCC* 2003) |
| **Approximate $F_\infty$ within factor $< 2$** | $\Omega(n)$ | 2-Party One-Way Indexing $\text{INDEX}_n$ or $\text{DISJ}_{n, 2}$ (Alon, Matias & Szegedy, *JCSS* 1999) |
| **Multipass $p$-Pass $F_k$ ($k > 2$)** | $\Omega(n^{1 - 2/k} / p)$ | Bidirectional Multiparty Information Complexity (Chakrabarti, Khot & Sun, *CCC* 2003; Woodruff & Zhang, *STOC* 2012) |

---

## 9. Connections with Other Techniques

1. **[Dynamic Graph Algorithms (`../dynamic-graph-algorithms-and-cell-probe/`)](../dynamic-graph-algorithms-and-cell-probe/README.md)**: As seen in Module 7, Kapron–King–Mountjoy (2013) dynamic connectivity and Ahn–Guha–McGregor (*SODA* 2012) turnstile graph sketching both compress the vertex-edge incidence matrix of a graph using linear $\ell_0$-sampling sketches over $\mathbb{F}_2$.
2. **[Metric Embeddings (`../metric-embeddings-bourgain-and-frt/`)](../metric-embeddings-bourgain-and-frt/README.md)**: The AMS $F_2$ sketch is a 4-wise-independent derandomization of the **Johnson–Lindenstrauss (1984) Lemma**! Furthermore, **Kane & Nelson (*STOC* 2012 / *J. ACM* 2014)** unified Count-Sketch and Johnson–Lindenstrauss into **Sparse JL Transforms**, achieving $O(\epsilon^{-1} \log(1/\delta))$ non-zeros per column with target dimension $O(\epsilon^{-2} \log(1/\delta))$.
3. **[Information Theory & Communication Complexity (`03-beyond-tda/branches/08-information-theory-and-coding/`)](../../03-beyond-tda/branches/08-information-theory-and-coding/README.md)**: Streaming lower bounds catalyzed the creation of **Information Complexity** ($\text{IC}_\mu(\Pi)$), using mutual information and Hellinger distance direct-sum theorems to bound multi-party communication.
4. **[Differential Privacy & Continual Observation (`../../03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md`)](../../03-beyond-tda/other-fields/differential-privacy-and-continual-observation.md)**: Differential Privacy provides the breakthrough mechanism to convert oblivious-adversary streaming sketches into **adversarially robust** streaming algorithms.

---

## 10. Current Active Research Directions (2020–2026)

1. **Adversarially Robust Streaming & Flip-Number Bounds**:
   - **Ben-Eliezer, Jayaram, Woodruff & Yogev (*PODS* 2020 / *J. ACM* 2022)** introduced the **flip number** $\lambda_{\epsilon, m}$ (the number of times the stream function value changes by $(1 \pm \epsilon)$) and showed via sketch switching that any oblivious streaming algorithm can be made adversarially robust with space overhead $O(\lambda_{\epsilon, m})$.
   - **Hassidim, Kaplan, Mansour, Matias & Stemmer (*NeurIPS* 2020)** and **Woodruff & Zhou (*FOCS* 2021)** reduced this overhead to $\tilde{O}(\sqrt{\lambda_{\epsilon, m}})$ by aggregating independent sketches through a **Differentially Private** median mechanism—protecting the internal random seeds from adaptive reconstruction attacks!
   - **Chakrabarti,arti, Ghosh, Stoeckl & Chakrabarti (*FOCS* 2022 / *STOC* 2023)** proved tight separation bounds between oblivious and adversarially robust streaming space complexity.
2. **Optimal Approximate Counting (Nelson & Yu, PODS 2022)**:
   - Closed the 44-year-old optimality question for Morris's counter, proving that $\Theta(\log \log m + \log(1/\epsilon) + \log \log(1/\delta))$ bits is both necessary and sufficient.
3. **Pan-Privacy and Continual Release Sketching (2023–2026)**:
   - Designing linear sketches that simultaneously achieve optimal space, differential privacy under continual observation, and adversarial robustness.

---

## 11. Explicit Mastery Checklist

Before proceeding to the next module, verify that you can do the following from first principles without consulting notes:

- [ ] Distinguish Cash-Register, Strict Turnstile, and General Turnstile streams, and explain why reservoir sampling and Count-Min Sketch fail on General Turnstile streams with negative coordinates.
- [ ] Prove by induction that Morris's counter satisfies $\mathbb{E}[2^{X_m} - 1] = m$ and $\text{Var}(2^{X_m} - 1) = \frac{m(m-1)}{2}$.
- [ ] Construct a 4-wise independent hash family over $\mathbb{F}_p$ using degree-3 polynomials in $4\lceil \log_2 p\rceil$ bits, and prove why 2-wise independence is sufficient for $\mathbb{E}[Z] = F_2(x)$ in AMS but 4-wise independence is strictly required to bound $\text{Var}(Z) \le 2 F_2(x)^2$.
- [ ] Derive the $\ell_1$ point-query guarantee of Count-Min Sketch via Markov's inequality and the $\ell_2$ point-query guarantee of Count-Sketch via Chebyshev's inequality + Hoeffding median amplification.
- [ ] Prove that for $x \in \mathbb{F}_p^n \setminus \{\mathbf{0}\}$ and $r \sim \text{Unif}(\mathbb{F}_p^n)$, $\Pr[\langle r, x \rangle \not\equiv 0 \pmod p] = \frac{p-1}{p}$, and write the exact unbiased normalization factor $\frac{p}{p-1}$.
- [ ] Prove the Bar-Yossef, Jayram, Kumar & Sivakumar (2004) $\Omega(n^{1-2/k})$ space lower bound for $F_k$ ($k > 2$) using $t$-party NIH Multiparty Disjointness with $t = \Theta(n^{1/k})$ players, and explain quantitatively why $2$-party Set Disjointness fails.

---

## 12. Graded Exercises (Levels 0–5)

The complete pedagogical suite of **15 standardized exercises** with detailed mathematical proofs, progressive `<details>` hints, and pure Python verification tests is organized in dedicated files:

- **Problem Set**: [`exercises/problems.md`](exercises/problems.md) — 15 exercises spanning Levels 0 through 5 (1 L0, 1 L1, 5 L2, 5 L4, 3 L5).
- **Complete Solutions**: [`exercises/solutions.md`](exercises/solutions.md) — Full step-by-step proofs, induction derivations, and executable verification harnesses.
- **Student Workspace**: [`workspace/my-solutions/02-advanced-tda/`](../../workspace/my-solutions/02-advanced-tda/) — Active worksheets for independent problem solving.
