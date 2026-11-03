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
| **Deterministic $\ell_1$ Heavy Hitters (Misra–Gries 1982)** | $O(\epsilon^{-1} (\log n + \log m))$ | $O(1)$ amortized | $O(1)$ | $x_i - \epsilon \|x\|_1 \le \hat{x}_i \le x_i$ |
| **Count-Min Point Query (Cormode–Muthukrishnan 2005)** | $O(\epsilon^{-1} \log(1/\delta) (\log n + \log M))$ | $O(\log(1/\delta))$ | $O(\log(1/\delta))$ | $x_i \le \hat{x}_i \le x_i + \epsilon \|x\|_1$ |
| **Count-Sketch Point Query (Charikar et al. 2002)** | $O(\epsilon^{-2} \log(1/\delta) (\log n + \log M))$ | $O(\log(1/\delta))$ | $O(\log(1/\delta))$ | $|\hat{x}_i - x_i| \le \epsilon \|x_{-k}\|_2$ |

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
3. **[Information Theory & Communication Complexity (`../../03-beyond-tda/information-theory/`)](../../03-beyond-tda/information-theory/README.md)**: Streaming lower bounds catalyzed the creation of **Information Complexity** ($\text{IC}_\mu(\Pi)$), using mutual information and Hellinger distance direct-sum theorems to bound multi-party communication.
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

## 12. Graded Exercises (Levels 0–5) with Complete Hidden Solutions

### Exercise 1 (`Level 0` — Warmup: Manual Trace of AMS $F_2$ Sketch & Count-Min vs. Count-Sketch)
**Learning Objectives**: Compute exact frequency moments and trace an AMS Tug-of-War projection and Count-Sketch update by hand.

**Statement**:
Consider a universe of size $n = 4$ with frequency vector $x = (4, -2, 0, 3)^T \in \mathbb{Z}^4$ resulting from a General Turnstile stream.
1. Compute the exact values of $F_0(x)$, $F_1(x)$, $F_2(x)$, and $F_\infty(x)$.
2. Suppose a 4-wise independent Rademacher hash realization gives $\xi = (+1, -1, +1, -1)^T$. Compute the linear sketch $Y = \langle \xi, x \rangle$, the AMS estimate $Z = Y^2$, and the relative error $|Z - F_2(x)| / F_2(x)$.
3. Suppose a second independent Rademacher realization gives $\xi' = (+1, +1, -1, +1)^T$. Compute $Z' = \langle \xi', x \rangle^2$ and the average $\bar{Z} = \frac{1}{2}(Z + Z')$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Exact Frequency Moments**:
   - $F_0(x) = |\{i \in \{1, 2, 3, 4\} : x_i \ne 0\}| = |\{1, 2, 4\}| = 3$.
   - $F_1(x) = |4| + |-2| + |0| + |3| = 4 + 2 + 0 + 3 = 9$.
   - $F_2(x) = 4^2 + (-2)^2 + 0^2 + 3^2 = 16 + 4 + 0 + 9 = 29$.
   - $F_\infty(x) = \max(|4|, |-2|, |0|, |3|) = 4$.

2. **First AMS Realization $\xi = (+1, -1, +1, -1)^T$**:
   $$Y = (+1)(4) + (-1)(-2) + (+1)(0) + (-1)(3) = 4 + 2 + 0 - 3 = 3$$
   $$Z = Y^2 = 3^2 = 9$$
   The relative error of this single realization is $|9 - 29| / 29 = 20 / 29 \approx 0.6897$.

3. **Second AMS Realization $\xi' = (+1, +1, -1, +1)^T$**:
   $$Y' = (+1)(4) + (+1)(-2) + (-1)(0) + (+1)(3) = 4 - 2 + 0 + 3 = 5$$
   $$Z' = (Y')^2 = 5^2 = 25$$
   The two-sample average is $\bar{Z} = \frac{9 + 25}{2} = 17$ (reducing the relative error to $12/29 \approx 0.4138$). Note that over all $2^4 = 16$ sign patterns in $\{-1, +1\}^4$, the exact average of $Y^2$ is $\mathbb{E}[Y^2] = 29 = F_2(x)$. $\blacksquare$
</details>

---

### Exercise 2 (`Level 0` — Warmup: Exact Normalization of Linear Sketches over $\mathbb{F}_p$)
**Learning Objectives**: Derive the exact probability distribution of random modular inner products over $\mathbb{F}_p$ and eliminate the $p=2$ normalization fallacy (Issue U25-1).

**Statement**:
Let $p \ge 2$ be a prime, let $x \in \mathbb{Z}^n$ be a frequency vector maintained in a turnstile stream, and let $r = (r_1, \dots, r_n) \sim \text{Unif}(\mathbb{F}_p^n)$. Define the scalar linear sketch $Z = \left(\sum_{i=1}^n r_i x_i\right) \bmod p \in \mathbb{F}_p$.
1. Prove that if there exists at least one coordinate $i^* \in [n]$ such that $x_{i^*} \not\equiv 0 \pmod p$, then $Z$ is uniformly distributed over $\{0, 1, \dots, p-1\}$, and hence:
   $$\Pr[Z \ne 0] = \frac{p - 1}{p}$$
2. Find the exact normalization constant $c_p$ such that $\widehat{I} = c_p \cdot \mathbf{1}[Z \ne 0]$ is an unbiased estimator of $\mathbf{1}[x \not\equiv \mathbf{0} \pmod p]$, and compute its variance when $x \not\equiv \mathbf{0} \pmod p$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Uniformity of $Z$ over $\mathbb{F}_p$**:
   Suppose $x_{i^*} \not\equiv 0 \pmod p$. Since $p$ is prime, $\mathbb{F}_p$ is a field, so $\gcd(x_{i^*}, p) = 1$ and $x_{i^*}$ has a unique multiplicative inverse $(x_{i^*})^{-1} \in \mathbb{F}_p \setminus \{0\}$.
   Fix any arbitrary assignment to the remaining $n - 1$ random coordinates $\{r_j\}_{j \ne i^*}$, and let $S_{-i^*} = \left(\sum_{j \ne i^*} r_j x_j\right) \bmod p$.
   For any target value $v \in \mathbb{F}_p$:
   $$Z \equiv v \pmod p \iff r_{i^*} x_{i^*} + S_{-i^*} \equiv v \pmod p \iff r_{i^*} \equiv (v - S_{-i^*}) \cdot x_{i^*}^{-1} \pmod p$$
   Because $r_{i^*}$ is chosen uniformly from $\mathbb{F}_p$ independently of $\{r_j\}_{j \ne i^*}$, this conditional probability is exactly $\frac{1}{p}$ for every $v \in \mathbb{F}_p$.
   In particular, for $v = 0$, $\Pr[Z = 0] = \frac{1}{p}$, so:
   $$\Pr[Z \ne 0] = 1 - \frac{1}{p} = \frac{p - 1}{p}$$

2. **Unbiased Normalization Factor $c_p$ and Variance**:
   - When $x \equiv \mathbf{0} \pmod p$, $Z = 0$ deterministically, so $\mathbf{1}[Z \ne 0] = 0$ and $\mathbb{E}[c_p \mathbf{1}[Z \ne 0]] = 0$ for any $c_p$.
   - When $x \not\equiv \mathbf{0} \pmod p$, we require:
     $$1 = \mathbb{E}\left[c_p \cdot \mathbf{1}[Z \ne 0]\right] = c_p \cdot \Pr[Z \ne 0] = c_p \cdot \frac{p - 1}{p} \implies c_p = \frac{p}{p - 1}$$
     (Note: $c_p = 2$ holds **only** for $p = 2$; for $p = 3$, $c_3 = \frac{3}{2}$; for $p = 5$, $c_5 = \frac{5}{4}$).
   - Since $\mathbf{1}[Z \ne 0] \sim \text{Bernoulli}\left(\frac{p-1}{p}\right)$, the variance of $\widehat{I} = \frac{p}{p-1}\mathbf{1}[Z \ne 0]$ when $x \not\equiv \mathbf{0} \pmod p$ is:
     $$\text{Var}(\widehat{I}) = \left(\frac{p}{p - 1}\right)^2 \cdot \frac{p - 1}{p} \cdot \frac{1}{p} = \frac{1}{p - 1} \quad \blacksquare$$
</details>

---

### Exercise 3 (`Level 1` — Basic Application: Explicit 4-Wise Independent Hash Construction & Why 2-Wise Independence Fails in AMS)
**Learning Objectives**: Construct a 4-wise independent hash family via degree-3 polynomials over $\mathbb{F}_p$ and construct an explicit counterexample showing that 2-wise independent signs can blow up $\text{Var}(Z)$ in the AMS sketch by a factor of $\Theta(n^2)$.

**Statement**:
1. Let $p > n$ be a prime. Prove that choosing $a_0, a_1, a_2, a_3 \sim \text{Unif}(\mathbb{F}_p)$ independently and setting $h_{\mathbf{a}}(x) = (a_3 x^3 + a_2 x^2 + a_1 x + a_0) \bmod p$ yields an exact 4-wise independent hash family over $\mathbb{F}_p$ using $4\lceil \log_2 p \rceil$ seed bits.
2. Construct an explicit 2-wise (even 3-wise!) independent distribution of signs $\xi = (\xi_1, \dots, \xi_n) \in \{-1, +1\}^n$ and a frequency vector $x \in \mathbb{R}^n$ such that $\mathbb{E}[\langle \xi, x \rangle^2] = F_2(x)$, yet:
   $$\text{Var}\big(\langle \xi, x \rangle^2\big) = \Omega\big(n \cdot (F_2(x))^2\big)$$
   proving that 2-wise (or 3-wise) independence is insufficient for the AMS $O(1/\epsilon^2)$ variance bound.

<details>
<summary>Complete Solution & Proof</summary>

1. **Vandermonde Proof of 4-Wise Independence**:
   Fix any 4 distinct domain elements $x_1, x_2, x_3, x_4 \in \{0, 1, \dots, n-1\} \subset \mathbb{F}_p$ and any 4 target values $y_1, y_2, y_3, y_4 \in \mathbb{F}_p$. The event $\bigwedge_{r=1}^4 (h_{\mathbf{a}}(x_r) = y_r)$ is equivalent to the $4 \times 4$ linear system over $\mathbb{F}_p$:
   $$\begin{pmatrix} 1 & x_1 & x_1^2 & x_1^3 \\ 1 & x_2 & x_2^2 & x_2^3 \\ 1 & x_3 & x_3^2 & x_3^3 \\ 1 & x_4 & x_4^2 & x_4^3 \end{pmatrix} \begin{pmatrix} a_0 \\ a_1 \\ a_2 \\ a_3 \end{pmatrix} \equiv \begin{pmatrix} y_1 \\ y_2 \\ y_3 \\ y_4 \end{pmatrix} \pmod p$$
   The coefficient matrix is a $4 \times 4$ Vandermonde matrix $V$, whose determinant in $\mathbb{F}_p$ is:
   $$\det(V) = \prod_{1 \le r < s \le 4} (x_s - x_r) \not\equiv 0 \pmod p$$
   since $x_1, x_2, x_3, x_4$ are distinct in $\mathbb{F}_p$. Because $\mathbb{F}_p$ is a field, $V$ is invertible, so there is a **unique** tuple $(a_0, a_1, a_2, a_3) = V^{-1} \mathbf{y} \in \mathbb{F}_p^4$ satisfying the system. Since $(a_0, a_1, a_2, a_3)$ is drawn uniformly from $\mathbb{F}_p^4$, this occurs with probability exactly $1 / p^4$.

2. **Counterexample Showing Failure of 2-Wise Independence for AMS Variance**:
   Let $n = 2^k - 1$, and identify each index $i \in \{1, \dots, n\}$ with a non-zero binary vector $v^{(i)} \in \mathbb{F}_2^k \setminus \{\mathbf{0}\}$.
   Draw a uniformly random seed $s \sim \text{Unif}(\mathbb{F}_2^k)$ (using only $k = \log_2(n+1)$ bits!), and define:
   $$\xi_i = (-1)^{\langle s, v^{(i)} \rangle \bmod 2} \in \{-1, +1\}$$
   - **Pairwise Independence**: For any $i \ne j$, $v^{(i)}$ and $v^{(j)}$ are two distinct non-zero vectors in $\mathbb{F}_2^k$, which are linearly independent over $\mathbb{F}_2$. Thus $(\langle s, v^{(i)} \rangle, \langle s, v^{(j)} \rangle)$ is uniformly distributed over $\mathbb{F}_2^2$, making $\{\xi_1, \dots, \xi_n\}$ pairwise independent! Hence $\mathbb{E}[\langle \xi, x \rangle^2] = F_2(x)$ for every $x \in \mathbb{R}^n$.
   - **Catastrophic Variance Blowup on $x = \mathbf{1}_n = (1, 1, \dots, 1)^T$**:
     Notice that $F_2(\mathbf{1}_n) = n$.
     However, when the seed $s = \mathbf{0} \in \mathbb{F}_2^k$ (which occurs with probability $2^{-k} = \frac{1}{n + 1}$!), we have $\langle \mathbf{0}, v^{(i)} \rangle = 0$ for **all** $i \in [n]$, so $\xi_i = +1$ for all $i$ and:
     $$Y = \sum_{i=1}^n \xi_i = n \implies Z = Y^2 = n^2$$
     For all other $2^k - 1 = n$ seeds $s \ne \mathbf{0}$, exactly $2^{k-1} - 1$ vectors have $\langle s, v^{(i)} \rangle = 0$ and $2^{k-1}$ have $\langle s, v^{(i)} \rangle = 1$, so $Y = -1$ and $Z = 1$.
     Thus $\mathbb{E}[Z] = \frac{1}{n+1} n^2 + \frac{n}{n+1}(1) = \frac{n(n+1)}{n+1} = n = F_2(\mathbf{1}_n)$, **but** the second moment is:
     $$\mathbb{E}[Z^2] = \frac{1}{n + 1} (n^2)^2 + \frac{n}{n + 1} (1^2) = \frac{n^4 + n}{n + 1} = \Theta(n^3)$$
     Therefore:
     $$\text{Var}(Z) = \mathbb{E}[Z^2] - (\mathbb{E}[Z])^2 = \Theta(n^3) - n^2 = \Theta(n^3) = \Theta\big(n \cdot (F_2(\mathbf{1}_n))^2\big) \gg 2 (F_2(\mathbf{1}_n))^2 \quad \blacksquare$$
</details>

---

### Exercise 4 (`Level 2` — Core Mastery: Misra–Gries Deterministic Heavy Hitters Analysis)
**Learning Objectives**: Prove the exact deterministic additive error bound of the Misra–Gries (1982) frequent-items algorithm in the Cash-Register model.

**Statement**:
In a Cash-Register stream $\sigma = \langle i_1, i_2, \dots, i_m \rangle$ of length $m = \|x\|_1$, the **Misra–Gries Algorithm** (*Sci. Comput. Program.* 1982) maintains a dictionary $T$ of at most $k$ `(item, count)` pairs:
- When $i_t$ arrives: if $i_t \in T$, increment $T[i_t] \leftarrow T[i_t] + 1$; else if $|T| < k$, insert $T[i_t] \leftarrow 1$; else ($i_t \notin T$ and $|T| = k$), decrement $T[j] \leftarrow T[j] - 1$ for all $j \in T$ and remove any key whose counter reaches $0$.
Prove that at the end of the stream, for every item $i \in [n]$, the reported estimate $\hat{x}_i$ ($T[i]$ if $i \in T$ else $0$) satisfies:
$$x_i - \frac{m}{k + 1} \le \hat{x}_i \le x_i$$

<details>
<summary>Complete Solution & Proof</summary>

1. **Upper Bound ($\hat{x}_i \le x_i$)**:
   Counter $T[i]$ is initialized to $0$ (implicitly) and is incremented by $+1$ only when item $i$ explicitly arrives in the stream, and never increases otherwise. Since decrements only subtract from $T[i]$, we have $\hat{x}_i \le x_i$ for every $i \in [n]$.

2. **Lower Bound ($\hat{x}_i \ge x_i - \frac{m}{k+1}$) via Charging Argument**:
   - Let $D$ be the total number of times the **global decrement step** (branch 3: $i_t \notin T$ and $|T| = k$) is executed during the stream.
   - Whenever branch 3 is executed on incoming item $i_t$, we can associate this event with a bundle of **$k + 1$ distinct items**: the incoming item $i_t$ itself (which is not inserted into $T$) together with the $k$ distinct items currently stored in $T$ (each of which has its counter decremented by $1$).
   - Thus, each execution of branch 3 "destroys" exactly $k + 1$ stream arrivals from the total counter sum $\sum_{j \in T} T[j]$.
   - Specifically, at the end of the stream:
     $$\sum_{j \in T} \hat{x}_j = m - (k + 1) D \ge 0 \implies D = \frac{m - \sum_{j \in T} \hat{x}_j}{k + 1} \le \frac{m}{k + 1}$$
   - On the other hand, for any fixed item $i \in [n]$, every arrival of $i$ in the stream that is not reflected in $\hat{x}_i$ was lost *either* because $i$ arrived during an execution of branch 3, *or* because $T[i]$ was decremented by $1$ during an execution of branch 3. Since $i$ can participate at most once in each of the $D$ bundles of size $k + 1$, at most $D$ occurrences of $i$ were ever lost!
   - Therefore:
     $$x_i - \hat{x}_i \le D \le \frac{m - \sum_{j \in T} \hat{x}_j}{k + 1} \le \frac{m}{k + 1} \implies \hat{x}_i \ge x_i - \frac{m}{k + 1} \quad \blacksquare$$
</details>

---

### Exercise 5 (`Level 2` — Core Mastery: Flajolet–Martin & HyperLogLog Harmonic Mean Analysis)
**Learning Objectives**: Understand trailing-zero cardinality estimation and prove why the harmonic mean in HyperLogLog suppresses exponential tail variance.

**Statement**:
In a classic Flajolet–Martin ($F_0$) register, let $h : [n] \to \{0, 1\}^\infty$ be an idealized uniform hash function, and for any non-empty set $S \subseteq [n]$ of $d = |S|$ distinct elements, let $R = \max_{x \in S} \rho(h(x))$, where $\rho(y) \in \{1, 2, \dots\}$ is the position of the first $1$-bit in $y$ (so $\Pr[\rho(h(x)) = k] = 2^{-k}$ and $\Pr[\rho(h(x)) \ge k] = 2^{-(k-1)}$).
1. Prove that although $2^R$ is heuristically of order $\Theta(d)$, the expected value $\mathbb{E}[2^R] = +\infty$ diverges!
2. Show that for the reciprocal variable $W = 2^{-R}$, both $\mathbb{E}[W]$ and $\text{Var}(W)$ are finite and satisfy $\mathbb{E}[W] = \Theta(1/d)$, explaining why **HyperLogLog** (Flajolet, Fusy, Gandouet & Meunier, *AofA* 2007) uses the **harmonic mean** $\left(\frac{1}{m}\sum_{j=1}^m 2^{-R_j}\right)^{-1}$ across $m$ substreams rather than the arithmetic mean.

<details>
<summary>Complete Solution & Proof</summary>

1. **Divergence of the Arithmetic Estimator $\mathbb{E}[2^R] = \infty$**:
   For any integer $k \ge 1$, the event $\{R < k\}$ occurs if and only if all $d$ distinct elements in $S$ have $\rho(h(x)) < k$. Since $\Pr[\rho(h(x)) \ge k] = 2^{-(k-1)}$:
   $$\Pr[R < k] = \left(1 - 2^{-(k-1)}\right)^d$$
   Therefore, for large $k \gg \log_2 d$:
   $$\Pr[R = k] = \Pr[R < k + 1] - \Pr[R < k] = \left(1 - 2^{-k}\right)^d - \left(1 - 2^{-(k-1)}\right)^d = d \cdot 2^{-k} + O\left(d^2 2^{-2k}\right)$$
   Consequently, when we compute $\mathbb{E}[2^R]$:
   $$\mathbb{E}[2^R] = \sum_{k=1}^\infty 2^k \Pr[R = k] = \sum_{k=1}^\infty 2^k \left(d \cdot 2^{-k} + O(d^2 2^{-2k})\right) = \sum_{k=1}^\infty \left(d + O(d^2 2^{-k})\right) = +\infty$$
   Because $\Pr[R = k] \sim d \cdot 2^{-k}$ decays at the exact same geometric rate $2^{-k}$ at which $2^k$ grows, a single rare outlier $R = k \gg \log_2 d$ blows up the arithmetic expectation and variance to infinity!

2. **Finite Expectation and Variance of the Harmonic Term $W = 2^{-R}$**:
   Consider $W = 2^{-R} \in (0, 1/2]$. Since $0 < W \le 1/2$ is strictly bounded, all moments of $W$ are finite!
   Specifically:
   $$\mathbb{E}[2^{-R}] = \sum_{k=1}^\infty 2^{-k} \Pr[R = k]$$
   Using Poisson approximation $\Pr[R \le k] \approx e^{-d 2^{-k}}$, let $t = d 2^{-k}$. Approximating the sum by an integral over $u = 2^{-k} \in (0, 1)$ (or via Mellin transforms as in Flajolet et al. 2007):
   $$\mathbb{E}[2^{-R}] = \frac{\alpha_1 + o(1)}{d} \quad \text{where } \alpha_1 = \int_0^\infty \left(\log_2 t\text{-periodic factor}\right) \approx \frac{\Gamma(2)\ln 2}{d}$$
   and similarly $\mathbb{E}[2^{-2R}] = O(1/d^2)$, so $\text{Var}(2^{-R}) = O(1/d^2)$.
   Averaging $W_j = 2^{-R_j}$ across $m$ substreams gives $\bar{W} = \frac{1}{m}\sum_{j=1}^m 2^{-R_j}$ with relative standard deviation $O(1/\sqrt{m})$ (specifically $\approx 1.04 / \sqrt{m}$ after bias correction $\alpha_m$), and inverting $\bar{W}$ yields the HyperLogLog harmonic mean estimator $\widehat{F}_0 = \alpha_m m^2 \left(\sum_{j=1}^m 2^{-R_j}\right)^{-1}$. $\blacksquare$
</details>

---

### Exercise 6 (`Level 3` — Advanced: Stronger Count-Sketch Tail Guarantee $|\hat{x}_i - x_i| \le \epsilon \|x_{-k}\|_2$)
**Learning Objectives**: Prove that Count-Sketch with width $w = \Theta(k / \epsilon^2)$ achieves error bounded by the **$k$-tail $\ell_2$ norm** $\|x_{-k}\|_2$, where the $k$ heaviest coordinates are completely removed from the error term.

**Statement**:
For any vector $x \in \mathbb{R}^n$ and integer $k \ge 1$, let $H_k \subseteq [n]$ denote the indices of the $k$ coordinates of $x$ with the largest absolute values $|x_j|$, and let $x_{-k} \in \mathbb{R}^n$ be the tail vector obtained by zeroing out $H_k$ (so $\|x_{-k}\|_2^2 = \sum_{j \notin H_k} x_j^2$).
Prove that in a Count-Sketch with table width $w = \max\left(4k,\ \lceil 8 / \epsilon^2 \rceil\right)$ and depth $d = \lceil 16 \ln(1/\delta) \rceil$, for every $i \in [n]$, the median estimate $\hat{x}_i$ satisfies:
$$\Pr\left[|\hat{x}_i - x_i| \le \epsilon \|x_{-k}\|_2\right] \ge 1 - \delta$$

<details>
<summary>Complete Solution & Proof</summary>

1. **Separating Heavy Head $H_k$ from Light Tail $[n] \setminus H_k$ in a Single Row $r$**:
   Fix a target coordinate $i \in [n]$ and a row $r \in [d]$ with bucket hash $h_r : [n] \to [w]$ and sign hash $s_r : [n] \to \{-1, +1\}$.
   The row-$r$ estimate for $x_i$ is:
   $$Y_r = s_r(i) C[r, h_r(i)] = x_i + \underbrace{\sum_{j \in H_k \setminus \{i\}} x_j s_r(i) s_r(j) \mathbf{1}[h_r(j) = h_r(i)]}_{E_{\text{head}}} + \underbrace{\sum_{j \notin H_k \cup \{i\}} x_j s_r(i) s_r(j) \mathbf{1}[h_r(j) = h_r(i)]}_{E_{\text{tail}}}$$

2. **Bounding the Heavy Head Collision Probability**:
   By pairwise independence of $h_r$ and Boole's union bound over the at most $k$ elements of $H_k \setminus \{i\}$:
   $$\Pr[\mathcal{E}_{\text{head-collision}}] := \Pr\left[\exists j \in H_k \setminus \{i\} : h_r(j) = h_r(i)\right] \le \sum_{j \in H_k \setminus \{i\}} \frac{1}{w} \le \frac{k}{w} \le \frac{k}{4k} = \frac{1}{4}$$
   Whenever $\mathcal{E}_{\text{head-collision}}$ does **not** occur (which happens with probability $\ge 3/4$), $E_{\text{head}} = 0$ identically!

3. **Bounding the Light Tail Variance via Chebyshev**:
   Notice that $E_{\text{tail}}$ has mean $\mathbb{E}[E_{\text{tail}}] = 0$ and variance:
   $$\text{Var}(E_{\text{tail}}) = \sum_{j \notin H_k \cup \{i\}} x_j^2 \Pr[h_r(j) = h_r(i)] \le \frac{\|x_{-k}\|_2^2}{w} \le \frac{\epsilon^2 \|x_{-k}\|_2^2}{8}$$
   By Chebyshev's inequality:
   $$\Pr\left[|E_{\text{tail}}| > \epsilon \|x_{-k}\|_2\right] \le \frac{\text{Var}(E_{\text{tail}})}{\epsilon^2 \|x_{-k}\|_2^2} \le \frac{1}{8}$$

4. **Combining Both Events & Median Amplification**:
   By the union bound in row $r$:
   $$\Pr\left[|Y_r - x_i| > \epsilon \|x_{-k}\|_2\right] \le \Pr[\mathcal{E}_{\text{head-collision}}] + \Pr\left[|E_{\text{tail}}| > \epsilon \|x_{-k}\|_2\right] \le \frac{1}{4} + \frac{1}{8} = \frac{3}{8} < \frac{1}{2}$$
   Because each row $r \in \{1, \dots, d\}$ fails with probability at most $3/8$, taking the median $\hat{x}_i = \text{median}_{1 \le r \le d} Y_r$ over $d = \lceil 16 \ln(1/\delta) \rceil$ independent rows and applying Hoeffding's inequality (with gap $1/2 - 3/8 = 1/8$) gives failure probability at most $\exp(-2 d (1/8)^2) = \exp(-d / 32) \le \delta$. $\blacksquare$
</details>

---

### Exercise 7 (`Level 3` — Advanced: Turnstile Graph Connectivity via Linear Cut Sketches)
**Learning Objectives**: Synthesize streaming linear sketches (Module 8) and KKM cut sampling (Module 7) to prove the Ahn–Guha–McGregor (2012) $O(n \text{ polylog } n)$-space Semi-Streaming Dynamic Connectivity theorem.

**Statement**:
In a **Turnstile Graph Stream**, edges of an $n$-vertex undirected graph $G = (V, E)$ are inserted and deleted in a single pass, and we only have $O(n \text{ polylog } n)$ bits of space (the **Semi-Streaming** regime, which is $o(n^2)$ for dense graphs).
Show how maintaining $\Theta(\log n)$ independent KKM $\ell_0$-sampling linear sketches per vertex $u \in V$ allows an algorithm to reconstruct a full spanning forest $F$ of the final graph $G$ at the end of the turnstile stream with high probability $1 - 1/\text{poly}(n)$ using $O(n \log^4 n)$ bits of space.

<details>
<summary>Complete Solution & Proof</summary>

**Ahn, Guha & McGregor (*SODA* 2012) Borůvka Sketching Algorithm**:
1. **Signed Vertex-Edge Incidence Formulation**:
   Orient each potential edge $e = \{u, v\}$ with $u < v$ from $u$ to $v$, and for each vertex $u \in V$ define its signed incidence vector $x^{(u)} \in \{-1, 0, +1\}^{\binom{n}{2}}$ by:
   $$x^{(u)}_e = \begin{cases} +1 & \text{if } e = \{u, v\} \in E \text{ and } u < v \\ -1 & \text{if } e = \{v, u\} \in E \text{ and } v < u \\ 0 & \text{otherwise} \end{cases}$$
   Notice that for any vertex subset $S \subseteq V$, summing the incidence vectors over $u \in S$ (over $\mathbb{R}$ or $\mathbb{F}_2$) cancels every internal edge $e \in E(S, S)$ because $x^{(u)}_e + x^{(v)}_e = (+1) + (-1) = 0$! Thus:
   $$\text{supp}\left(\sum_{u \in S} x^{(u)}\right) = \delta(S) = E(S, V \setminus S)$$

2. **Streaming Phase**:
   During the single turnstile pass, maintain for each vertex $u \in V$, $L = \lceil \log_2 n \rceil$ independent linear $\ell_0$-sampler sketches $\mathcal{S}_1(x^{(u)}), \dots, \mathcal{S}_L(x^{(u)})$, each configured with failure probability $\delta_0 = 1 / n^3$ (requiring $O(\log^3 n)$ bits per $\ell_0$-sampler, so $O(n \log^4 n)$ bits total across all $n$ vertices and $L$ rounds).
   Because each $\mathcal{S}_r$ is a linear map, edge insertions and deletions update $\mathcal{S}_r(x^{(u)})$ and $\mathcal{S}_r(x^{(v)})$ in $O(\text{polylog } n)$ time.

3. **Post-Processing Phase via $L = \lceil \log_2 n \rceil$ Rounds of Borůvka's Algorithm**:
   Initialize connected components $\mathcal{C}_0 = \{\{1\}, \{2\}, \dots, \{n\}\}$ and spanning forest $F = \emptyset$.
   For round $r = 1, 2, \dots, L = \lceil \log_2 n \rceil$:
   - For each current connected component $C \in \mathcal{C}_{r-1}$:
     - By linearity of the sketch $\mathcal{S}_r$, compute the component sketch:
       $$\mathcal{S}_r\left(\sum_{u \in C} x^{(u)}\right) = \sum_{u \in C} \mathcal{S}_r(x^{(u)})$$
     - Query this combined $\ell_0$-sampler to recover one outgoing edge $e_C \in \delta(C)$ (if $\delta(C) \ne \emptyset$) with probability $\ge 1 - n^{-3}$.
   - Add all sampled outgoing edges $\{e_C\}$ (breaking cycles via DSU) to $F$, and merge the connected components in $\mathcal{C}_{r-1}$ to form $\mathcal{C}_r$.
   - Note that we use a **fresh** independent sketch $\mathcal{S}_r$ in round $r$ because the partition $\mathcal{C}_{r-1}$ depends on the randomness of rounds $1, \dots, r-1$!
   - In each round $r$, every non-isolated connected component $C \in \mathcal{C}_{r-1}$ merges with at least one other component, reducing the number of non-isolated components by at least a factor of $2$. Thus after $L = \lceil \log_2 n \rceil$ rounds, $F$ is a valid spanning forest of $G$ with probability at least $1 - n \log_2 n \cdot n^{-3} \ge 1 - n^{-1}$. $\blacksquare$
</details>

---

### Exercise 8 (`Level 4` — Reductions & Lower Bounds: $\Omega(n)$ Space Lower Bound for $F_\infty$ via $\text{INDEX}_n$)
**Learning Objectives**: Prove an unconditional linear-space lower bound in the Cash-Register streaming model via one-way communication complexity of $\text{INDEX}_n$.

**Statement**:
In the one-way two-party communication problem $\text{INDEX}_n$, Alice holds a bitstring $z \in \{0, 1\}^n$, Bob holds an index $j \in [n]$, Alice sends a single message $M$ to Bob, and Bob must output $z_j$ with probability at least $2/3$. By Shannon information theory (Kushilevitz & Nisan, 1997), the randomized one-way communication complexity satisfies $R_{1/3}^{\to}(\text{INDEX}_n) = \Omega(n)$ bits.
Prove that any randomized one-pass Cash-Register streaming algorithm $\mathcal{A}$ that approximates $F_\infty(x) = \max_{1 \le i \le n} x_i$ within a multiplicative factor strictly less than $\frac{3}{2}$ (i.e., returns $\widehat{F}_\infty$ satisfying $\frac{2}{3} F_\infty(x) < \widehat{F}_\infty \le F_\infty(x)$ or $|\widehat{F}_\infty - F_\infty(x)| < \frac{1}{2}$) with probability $\ge 2/3$ requires $S(n) = \Omega(n)$ bits of space.

<details>
<summary>Complete Solution & Proof</summary>

**Reduction from $\text{INDEX}_n$ to Streaming $F_\infty$**:
Suppose $\mathcal{A}$ is a one-pass Cash-Register streaming algorithm using $S(n)$ bits of memory that distinguishes $F_\infty(x) = 1$ from $F_\infty(x) = 2$ with success probability $\ge 2/3$ (which is guaranteed by any multiplicative factor $\alpha < \sqrt{2}$, or any additive error $< 1/2$, or one-sided factor $< 2$).
1. **Alice's Stream Construction**:
   Given $z \in \{0, 1\}^n$, Alice initializes $\mathcal{A}$ on an empty stream and feeds the update $(i, +1)$ for every index $i \in [n]$ such that $z_i = 1$.
   At the end of Alice's stream, the induced frequency vector is $x^{(A)} = z \in \{0, 1\}^n$.
   Alice sends the $S(n)$-bit memory state of $\mathcal{A}$ to Bob.
2. **Bob's Stream Extension**:
   Given his query index $j \in [n]$, Bob resumes $\mathcal{A}$ from Alice's $S(n)$-bit memory state and feeds a single increment $(j, +1)$ into $\mathcal{A}$.
   The final frequency vector is $x = z + e_j$.
3. **Case Analysis of $F_\infty(x)$**:
   - **If $z_j = 0$**: Then $x_j = 0 + 1 = 1$, and for all $i \ne j$, $x_i = z_i \in \{0, 1\}$. Therefore:
     $$F_\infty(x) = \max_{1 \le i \le n} x_i = 1$$
   - **If $z_j = 1$**: Then $x_j = 1 + 1 = 2$, while $x_i \in \{0, 1\}$ for $i \ne j$. Therefore:
     $$F_\infty(x) = \max_{1 \le i \le n} x_i = 2$$
4. **Conclusion**:
   Any algorithm $\mathcal{A}$ that approximates $F_\infty(x)$ within multiplicative factor $\alpha < \sqrt{2}$ (by thresholding at $\tau = \sqrt{2}$, since $\alpha \cdot 1 < \sqrt{2} < \frac{2}{\alpha}$) allows Bob to determine whether $F_\infty(x) = 1$ ($z_j = 0$) or $F_\infty(x) = 2$ ($z_j = 1$) with probability $\ge 2/3$.
   Since the only communication from Alice to Bob was the $S(n)$-bit state of $\mathcal{A}$, we must have:
   $$S(n) \ge R_{1/3}^{\to}(\text{INDEX}_n) = \Omega(n) \text{ bits} \quad \blacksquare$$
</details>

---

### Exercise 9 (`Level 4` — Reductions & Lower Bounds: Why 2-Party Disjointness Fails and $t = \Theta(n^{1/k})$ NIH Players Succeed for $F_k$ Lower Bounds)
**Learning Objectives**: Master the Bar-Yossef–Jayram–Kumar–Sivakumar (2004) $t$-party NIH Multiparty Disjointness reduction for $F_k$ ($k > 2$) and rigorously verify why $t = \Theta(n^{1/k})$ players are required (Issue U25-2).

**Statement**:
Consider the $t$-Party Number-in-Hand (NIH) Disjointness problem $\text{DISJ}_{n, t}$, where $t$ players hold sets $S_1, \dots, S_t \subseteq [n]$ of size $\Theta(n / t)$ each, promised to either be pairwise disjoint ($\text{NO}$) or share a unique common element $i^* \in \bigcap_{r=1}^t S_r$ while being pairwise disjoint on $[n] \setminus \{i^*\}$ ($\text{YES}$).
1. Compute the exact range of $F_k(x)$ for $x = \sum_{r=1}^t \mathbf{1}_{S_r}$ in a $\text{NO}$ instance with $\sum_{r=1}^t |S_r| = m \le n$ versus a $\text{YES}$ instance with the same total cardinality $m$.
2. Show explicitly why setting $t = 2$ (standard 2-party Set Disjointness) fails to create a constant-factor multiplicative gap in $F_k(x)$ when $m = \Theta(n)$ and $k > 2$ is constant.
3. Determine the minimum number of players $t$ as a function of $n$ and $\epsilon$ needed so that $F_k(x_{\text{YES}}) \ge (1 + 3\epsilon) F_k(x_{\text{NO}})$ when $m = \Theta(n)$, and combine this with the NIH communication lower bound $R_{1/3}(\text{DISJ}_{n, t}) = \Omega(n / t)$ (total communication across $t$ players) to derive the streaming space lower bound $S = \Omega(n^{1 - 2/k} / \epsilon^{2/k})$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Exact Calculation of $F_k(x_{\text{NO}})$ vs. $F_k(x_{\text{YES}})$**:
   Let $m = \sum_{r=1}^t |S_r| \le n$ be the total number of elements across all $t$ players.
   - **In a $\text{NO}$ instance** (pairwise disjoint): exactly $m$ coordinates of $x$ equal $1$, and $n - m$ coordinates equal $0$. Thus:
     $$F_k(x_{\text{NO}}) = m \cdot 1^k = m$$
   - **In a $\text{YES}$ instance** (one $t$-way intersection $i^*$): coordinate $i^*$ has $x_{i^*} = t$, and the remaining $m - t$ elements are pairwise disjoint (giving $m - t$ coordinates of value $1$). Thus:
     $$F_k(x_{\text{YES}}) = (m - t) \cdot 1^k + 1 \cdot t^k = m + (t^k - t)$$

2. **Why $t = 2$ Fails for Constant-Factor $F_k$ Approximation**:
   When $t = 2$ and $m = \Theta(n)$:
   $$F_k(x_{\text{NO}}) = m \quad \text{and} \quad F_k(x_{\text{YES}}) = m + (2^k - 2)$$
   The relative difference is:
   $$\frac{F_k(x_{\text{YES}}) - F_k(x_{\text{NO}})}{F_k(x_{\text{NO}})} = \frac{2^k - 2}{m} = \Theta\left(\frac{1}{n}\right) \xrightarrow{n \to \infty} 0$$
   For any constant approximation parameter $\epsilon > 0$ (or even $\epsilon \gg n^{-1}$), a $(1 \pm \epsilon)$-approximation algorithm is legally permitted to return $m$ on both $x_{\text{NO}}$ and $x_{\text{YES}}$! (Attempting to scale the coordinates by a weight $w$ does not change the ratio $\frac{F_k(w x_{\text{YES}})}{F_k(w x_{\text{NO}})} = \frac{w^k (m + 2^k - 2)}{w^k m} = 1 + \frac{2^k - 2}{m}$ because $F_k(w x) = w^k F_k(x)$ is homogeneous of degree $k$!).

3. **Necessary Choice of $t = \Theta((\epsilon n)^{1/k})$ and Space Bound**:
   To achieve $F_k(x_{\text{YES}}) \ge (1 + 3\epsilon) F_k(x_{\text{NO}})$ when $m = \Theta(n)$, we need:
   $$m + t^k - t \ge (1 + 3\epsilon) m \iff t^k - t \ge 3\epsilon m \iff t = \Theta\left((\epsilon n)^{1/k}\right)$$
   Under this choice of $t$, a one-pass streaming algorithm $\mathcal{A}$ with space $S$ that $(1 \pm \epsilon)$-approximates $F_k$ solves $\text{DISJ}_{n, t}$ via $t - 1$ one-way messages of $S$ bits each, for a total communication of $(t - 1)S < t S$ bits.
   By the NIH Multiparty Disjointness theorem (Bar-Yossef, Jayram, Kumar & Sivakumar, *JCSS* 2004; Chakrabarti, Khot & Sun, *CCC* 2003; Jayram, *FOCS* 2009), the total communication across all $t$ players required to solve $\text{DISJ}_{n, t}$ is $\Omega(n / t)$ bits. Therefore:
   $$t \cdot S \ge \Omega\left(\frac{n}{t}\right) \implies S \ge \Omega\left(\frac{n}{t^2}\right) = \Omega\left(\frac{n}{(\epsilon n)^{2/k}}\right) = \Omega\left(\frac{n^{1 - 2/k}}{\epsilon^{2/k}}\right) \text{ bits} \quad \blacksquare$$
</details>

---

### Exercise 10 (`Level 5` — Research-Grade: Hardt–Woodruff Nullspace Attack & Differential Privacy Defense in Adversarial Streams)
**Learning Objectives**: Prove how an adaptive adversary breaks a static linear sketch $s = \Pi x \in \mathbb{R}^m$ in $O(m)$ rounds (Hardt & Woodruff, *STOC* 2013) and analyze how Differential Privacy over internal sketch copies defends against adaptive attacks (Hassidim et al., *NeurIPS* 2020).

**Statement**:
Let $\Pi \in \mathbb{R}^{m \times n}$ ($m < n$) be a sketching matrix held secretly by a streaming algorithm that outputs an estimate $\widehat{N}(x) = g(\Pi x)$ of $\|x\|_2^2$ after each stream update.
1. Suppose the algorithm outputs the exact projected norm $\|\Pi x\|_2^2$ after each query vector $x^{(t)}$. Prove that an adaptive adversary who knows nothing about $\Pi$ initially can learn the entire row space $\text{row}(\Pi) \subseteq \mathbb{R}^n$ in at most $O(m n)$ (or $O(m)$ Gaussian-probing) adaptive updates and subsequently construct a non-zero attack vector $z^* \in \mathbb{R}^n$ with $\|z^*\|_2 = 1$ such that $\Pi z^* = \mathbf{0}$.
2. Suppose instead that the streaming algorithm maintains $K$ independent sketches $\Pi^{(1)}, \dots, \Pi^{(K)}$ and answers each of $T$ adaptive queries using a $(\epsilon_{\text{DP}}, \delta_{\text{DP}})$-Differentially Private aggregation mechanism (treating the $K$ sketches as a dataset of $K$ records). Explain using the **Adaptive Composition & Generalization Theorem of Differential Privacy** (Dwork et al., *STOC* 2015; Bassily et al., *STOC* 2016; Hassidim et al., *NeurIPS* 2020) why $K = \tilde{O}(\sqrt{\lambda})$ sketches suffice to maintain accuracy across a stream of flip number $\lambda$.

<details>
<summary>Complete Solution & Proof</summary>

1. **Subspace Learning & Nullspace Attack on Static Linear Sketches**:
   - Let $Q = \Pi^T \Pi \in \mathbb{R}^{n \times n}$. Notice that $\text{rank}(Q) = \text{rank}(\Pi) \le m < n$, and for any vector $x \in \mathbb{R}^n$, $\|\Pi x\|_2^2 = x^T Q x$.
   - By the polarization identity, for any two vectors $u, v \in \mathbb{R}^n$:
     $$u^T Q v = \frac{1}{4}\left(\|\Pi(u + v)\|_2^2 - \|\Pi(u - v)\|_2^2\right)$$
   - By choosing $m + 1$ linearly independent vectors $u_1, \dots, u_{m+1} \in \mathbb{R}^n$ (e.g., standard basis vectors $e_1, \dots, e_{m+1}$) and querying $u_j \pm u_k$ (or using Hardt–Woodruff's correlated Gaussian sign-probing attack in $O(m)$ rounds when only $(1 \pm \epsilon)$-approximate answers are returned), the adversary reconstructs the $(m+1) \times (m+1)$ Gram matrix $G_{j, k} = u_j^T Q u_k = \langle \Pi u_j, \Pi u_k \rangle$.
   - Since $\text{rank}(G) \le \text{rank}(\Pi) \le m < m + 1$, $\det(G) = 0$. The adversary computes a non-zero vector $c = (c_1, \dots, c_{m+1})^T \in \ker(G) \setminus \{\mathbf{0}\}$ and sets:
     $$z^* = \frac{\sum_{j=1}^{m+1} c_j u_j}{\left\|\sum_{j=1}^{m+1} c_j u_j\right\|_2}$$
   - Then $\|z^*\|_2 = 1$, whereas:
     $$\|\Pi z^*\|_2^2 \propto c^T G c = 0 \implies \Pi z^* = \mathbf{0}$$
   - Injecting $\Delta x = M \cdot z^*$ into the stream changes the true norm $\|x\|_2$ by $\pm M$, while the sketch state $\Pi(x + M z^*) = \Pi x + M(\mathbf{0}) = \Pi x$ does not change by a single bit!

2. **Defense via Differential Privacy & Square-Root Flip-Number Scaling (Hassidim et al., 2020)**:
   - Let the stream have flip number $\lambda$ (so the true value $\|x^{(t)}\|_2$ changes by more than $(1 \pm \epsilon/2)$ at most $\lambda$ times). Using a Private Sparse Vector / AboveThreshold mechanism, the algorithm only needs to invoke the fresh estimator bank at the at most $\lambda$ flip times $t_1, \dots, t_\lambda$ (keeping the cached output at all intermediate steps).
   - At each flip time $t_r$, each of the $K$ independent sketches $\Pi^{(1)}, \dots, \Pi^{(K)}$ computes its individual estimate $y^{(j)}_r \approx \|x^{(t_r)}\|_2$. Instead of outputting the exact median, the algorithm outputs a **Differentially Private Median** (via the Exponential Mechanism or Private Quantiles) with privacy parameter $\epsilon_0 = \Theta(1 / \sqrt{\lambda \log(1/\delta_{\text{DP}})})$ per flip.
   - By the **Advanced Adaptive Composition Theorem** of Differential Privacy (Dwork, Rothblum & Vadhan, *FOCS* 2010), across $\lambda$ adaptive updates the transcript of all outputs is $(\epsilon_{\text{total}}, \delta_{\text{total}})$-differentially private with respect to the $K$ random seeds, where $\epsilon_{\text{total}} = O(\sqrt{\lambda \log(1/\delta_{\text{DP}})} \cdot \epsilon_0) = O(1)$ (e.g., $\epsilon_{\text{total}} = 0.1$).
   - By the **Transfer Theorem for Adaptive Data Analysis** (Bassily, Nissim, Smith, Steinke, Stemmer & Ullman, *STOC* 2016), because each individual sketch seed $\Pi^{(j)}$ is protected by $(0.1, \delta_{\text{total}})$-DP, the probability that $\Pi^{(j)}$ fails on the adaptively chosen vector $x^{(t_r)}$ is at most $e^{0.1} \cdot \Pr_{\text{oblivious}}[\text{fail}] + \delta_{\text{total}} \le 0.2$!
   - Thus at least $0.7 K$ of the $K$ sketches remain accurate at every flip step $t_r$ even against an adaptive adversary, and the DP median succeeds using only $K = \tilde{O}(\sqrt{\lambda})$ sketches—a quadratic improvement over the naive $K = O(\lambda)$ sketch-switching bound! $\blacksquare$
</details>

---

## References & Primary Literature

1. **Alon, N., Matias, Y., & Szegedy, M.** (1999). The space complexity of approximating the frequency moments. *Journal of Computer and System Sciences*, 58(1), 137–147. (Preliminary version in *STOC* 1996; **2005 Gödel Prize**).
2. **Morris, R.** (1978). Counting large numbers of events in small registers. *Communications of the ACM*, 21(10), 840–842.
3. **Flajolet, P., & Martin, G. N.** (1985). Probabilistic counting algorithms for data base applications. *Journal of Computer and System Sciences*, 31(2), 182–209.
4. **Flajolet, P., Fusy, É., Gandouet, O., & Meunier, F.** (2007). HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm. In *Discrete Mathematics and Theoretical Computer Science (AofA 2007)* (pp. 137–156).
5. **Misra, J., & Gries, D.** (1982). Finding repeated elements. *Science of Computer Programming*, 2(2), 143–152.
6. **Charikar, M., Chen, K., & Farach-Colton, M.** (2004). Finding frequent items in data streams. *Theoretical Computer Science*, 312(1), 3–15. (Preliminary version in *ICALP* 2002).
7. **Cormode, G., & Muthukrishnan, S.** (2005). An improved data stream summary: the count-min sketch and its applications. *Journal of Algorithms*, 55(1), 58–75.
8. **Bar-Yossef, Z., Jayram, T. S., Kumar, R., & Sivakumar, D.** (2004). An information statistics approach to data stream and communication complexity. *Journal of Computer and System Sciences*, 68(4), 702–732. (Preliminary version in *FOCS* 2002).
9. **Indyk, P., & Woodruff, D.** (2005). Optimal approximations of the frequency moments of data streams. In *Proceedings of the 37th Annual ACM Symposium on Theory of Computing (STOC 2005)* (pp. 202–208).
10. **Kane, D. M., Nelson, J., & Woodruff, D. P.** (2010). An optimal algorithm for the distinct elements problem. In *Proceedings of the 29th ACM SIGMOD-SIGACT-SIGART Symposium on Principles of Database Systems (PODS 2010)* (pp. 41–52).
11. **Hardt, M., & Woodruff, D. P.** (2013). How robust are linear sketches to adaptive inputs? In *Proceedings of the 45th Annual ACM Symposium on Theory of Computing (STOC 2013)* (pp. 121–130).
12. **Ben-Eliezer, O., Jayaram, R., Woodruff, D. P., & Yogev, E.** (2022). A framework for adversarially robust streaming algorithms. *Journal of the ACM*, 69(2), 1–33. (Preliminary version in *PODS* 2020).
13. **Hassidim, A., Kaplan, H., Mansour, Y., Matias, Y., & Stemmer, U.** (2020). Adversarially robust streaming via differential privacy. In *Advances in Neural Information Processing Systems (NeurIPS 2020)*, 33, 149–158.
