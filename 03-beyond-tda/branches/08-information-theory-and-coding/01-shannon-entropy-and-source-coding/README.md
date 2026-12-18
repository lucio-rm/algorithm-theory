# Sub-Branch 08.1 — Shannon Entropy and Source Coding

> **Parent Branch**: [Information Theory and Coding](../README.md)  
> **Companion Module**: [`information_and_coding.py`](../information_and_coding.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Suppose you transmit weather reports (`SUN`, `RAIN`, `CLOUDY`, `STORM`) across a binary link, where `SUN` happens $50\%$ of the time and `STORM` only $12.5\%$ of the time. A fixed-length $2$-bit code spends $2$ bits on every message, wasting bandwidth on frequent `SUN` symbols. **Lossless source coding** assigns short bitstrings to frequent symbols and longer bitstrings to rare ones—while guaranteeing the receiver can still parse a continuous stream of bits unambiguously without spaces (**prefix-free** codes).

Claude Shannon (1948) proved that **entropy** $H(X)$ is the exact, unbreakable thermodynamic floor for compression: no uniquely decodable code can average fewer than $H(X)$ bits per symbol, while Huffman coding and arithmetic coding approach $H(X)$ constructively.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\mathcal{X},\, m = \lvert \mathcal{X} \rvert$ | Finite discrete source alphabet of $m$ symbols. |
| $p(x) = \Pr[X = x]$ | Source probability mass function on $\mathcal{X}$ ($\sum_{x \in \mathcal{X}} p(x) = 1$). |
| $H(X)$ | Shannon entropy: $-\sum_{x \in \mathcal{X}} p(x) \log_2 p(x)$ (with $0 \log_2 0 \triangleq 0$). |
| $D_{\text{KL}}(P \parallel Q)$ | Kullback–Leibler divergence: $\sum_{x \in \mathcal{X}} P(x) \log_2 \frac{P(x)}{Q(x)}$ (bits). |
| $I(X; Y)$ | Mutual information: $H(X) - H(X \mid Y) = D_{\text{KL}}(P_{X,Y} \parallel P_X \otimes P_Y)$. |
| $C : \mathcal{X} \to \{0, 1\}^+$ | Binary source code assigning codeword $C(x)$ of length $\ell(x) = \lvert C(x) \rvert$ to each $x$. |
| $L(C) = \sum_{x \in \mathcal{X}} p(x) \ell(x)$ | Expected codeword length in bits per source symbol. |

- **Optimal Prefix-Free Source Coding**: Given distribution $p$ on $\mathcal{X}$, construct a prefix-free binary code $C$ minimizing $L(C)$ (equivalently satisfying Kraft's inequality $\sum_{x \in \mathcal{X}} 2^{-\ell(x)} \le 1$).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Gibbs' Information Inequality ($D_{\text{KL}} \ge 0$) & Source Coding Converse
**Theorem 3.1 (Information Inequality).** *For any two probability distributions $P, Q$ on $\mathcal{X}$, $D_{\text{KL}}(P \parallel Q) \ge 0$, with equality if and only if $P = Q$.*

*Proof (Step-by-Step via Strict Concavity of $\ln$).*
1. Let $A = \{x \in \mathcal{X} : P(x) > 0\}$. Using the elementary tangent bound $\ln t \le t - 1$ for all $t > 0$ (with equality iff $t = 1$, since $\frac{d^2}{dt^2}\ln t = -1/t^2 < 0$):
   $$-D_{\text{KL}}(P \parallel Q) = \frac{1}{\ln 2} \sum_{x \in A} P(x) \ln \frac{Q(x)}{P(x)} \le \frac{1}{\ln 2} \sum_{x \in A} P(x) \left(\frac{Q(x)}{P(x)} - 1\right).$$
2. Simplifying the right-hand side:
   $$\sum_{x \in A} \big(Q(x) - P(x)\big) = \sum_{x \in A} Q(x) - \sum_{x \in A} P(x) \le 1 - 1 = 0.$$
3. Thus $-D_{\text{KL}}(P \parallel Q) \le 0 \implies D_{\text{KL}}(P \parallel Q) \ge 0$. Equality requires both $Q(x)/P(x) = 1$ for all $x \in A$ and $\sum_{x \in A} Q(x) = 1$, i.e., $P(x) = Q(x)$ everywhere. $\blacksquare$

### B. Kraft–McMillan Inequality & Shannon's Source Coding Theorem (1948)
**Theorem 3.2 (Kraft 1949; McMillan 1956; Shannon 1948).** *Every uniquely decodable binary code satisfies $\sum_{x \in \mathcal{X}} 2^{-\ell(x)} \le 1$, and its expected length satisfies $H(X) \le L(C)$. Furthermore, Shannon–Fano rounding $\ell(x) = \lceil -\log_2 p(x) \rceil$ achieves $L(C) < H(X) + 1$.*

*Proof (Converse + Achievability).*
1. **McMillan's Kraft Bound**: For any $k \ge 1$, consider $\big(\sum_{x \in \mathcal{X}} 2^{-\ell(x)}\big)^k = \sum_{s = k}^{k \ell_{\max}} N_s 2^{-s}$, where $N_s$ is the number of $k$-tuples of codewords concatenating to a binary string of length $s$. By unique decodability, every distinct $k$-tuple produces a distinct binary string of length $s$, so $N_s \le 2^s$. Hence $\big(\sum 2^{-\ell(x)}\big)^k \le k \ell_{\max}$ for all $k \ge 1$. Taking $k$-th roots and letting $k \to \infty$ forces $\sum 2^{-\ell(x)} \le 1$.
2. **Entropy Lower Bound**: Define normalized distribution $Q(x) = \frac{2^{-\ell(x)}}{Z}$ where $Z = \sum_{y} 2^{-\ell(y)} \le 1$. Then:
   $$L(C) - H(X) = \sum_{x \in \mathcal{X}} p(x) \log_2 \frac{1}{2^{-\ell(x)}} + \sum_{x \in \mathcal{X}} p(x) \log_2 p(x) = D_{\text{KL}}(P \parallel Q) + \log_2 \frac{1}{Z} \ge 0 + 0 = 0.$$
3. **Shannon–Fano Upper Bound**: Setting $\ell(x) = \lceil -\log_2 p(x) \rceil$ ensures $2^{-\ell(x)} \le p(x)$, so $\sum 2^{-\ell(x)} \le \sum p(x) = 1$ (valid prefix-free tree exists!) and $L(C) = \sum p(x) \lceil -\log_2 p(x) \rceil < \sum p(x)(-\log_2 p(x) + 1) = H(X) + 1$. Blocking $N$ symbols together reduces overhead to $< 1/N$ bits/symbol. $\blacksquare$

---

## 4. Worked Numerical Trace

Consider a 4-symbol source $\mathcal{X} = \{A, B, C, D\}$ with dyadic distribution $P = (1/2, 1/4, 1/8, 1/8)$:
1. **Shannon Entropy**:
   $$H(X) = -\left(\frac{1}{2}\log_2 \frac{1}{2} + \frac{1}{4}\log_2 \frac{1}{4} + 2 \cdot \frac{1}{8}\log_2 \frac{1}{8}\right) = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{2}{8}(3) = \mathbf{1.75 \text{ bits/symbol}}.$$
2. **Huffman Tree Construction**:
   - Merge $C(1/8)$ and $D(1/8) \to N_1(1/4)$.
   - Merge $B(1/4)$ and $N_1(1/4) \to N_2(1/2)$.
   - Merge $A(1/2)$ and $N_2(1/2) \to \text{Root}(1)$.
   - Codewords: $A \mapsto \texttt{0}$ ($\ell=1$), $B \mapsto \texttt{10}$ ($\ell=2$), $C \mapsto \texttt{110}$ ($\ell=3$), $D \mapsto \texttt{111}$ ($\ell=3$).
   - Kraft sum: $2^{-1} + 2^{-2} + 2^{-3} + 2^{-3} = 0.5 + 0.25 + 0.125 + 0.125 = 1.000$.
   - Expected length: $L_{\text{Huff}} = \frac{1}{2}(1) + \frac{1}{4}(2) + \frac{1}{8}(3) + \frac{1}{8}(3) = \mathbf{1.75} = H(X)$ (zero redundancy!).
3. **Code Mismatch Penalty ($D_{\text{KL}}$)**: If a sender mistakenly assumes uniform $Q = (1/4, 1/4, 1/4, 1/4)$ and assigns $2$-bit codewords to all symbols ($L_Q = 2.00$), the extra wasted bits per symbol equal:
   $$D_{\text{KL}}(P \parallel Q) = \frac{1}{2}\log_2 2 + \frac{1}{4}\log_2 1 + 2\cdot\frac{1}{8}\log_2 \frac{1}{2} = 0.5 + 0 - 0.25 = \mathbf{0.25 \text{ bits}} = L_Q - H(X).$$

---

## 5. Complexity Comparison Table

| Source Coding Method | Redundancy vs. $H(X)$ | Runtime ($m = \lvert \mathcal{X} \rvert$, string length $N$) | Key Tradeoff |
| :--- | :--- | :--- | :--- |
| **Huffman Coding (1952)** | $< 1$ bit/symbol (up to $p_{\max}$) | $O(m \log m)$ build, $O(N)$ encode | Optimal symbol-by-symbol prefix code |
| **Shannon–Fano–Elias** | $< 2$ bits/symbol | $O(m)$ | Direct CDF interval midpoint construction |
| **Arithmetic / ANS Coding** | $< 2$ bits total over entire stream! | $O(N)$ | Achieves $H(X) + O(1/N)$ without symbol blocking |
| **Lempel–Ziv (LZ77 / LZ78)** | Universal: $\to H_{\text{rate}}$ as $N \to \infty$ | $O(N)$ | Requires zero prior knowledge of $p(x)$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Unbounded Redundancy on Skewed Alphabets**: If a binary source has $p(0) = 0.999, p(1) = 0.001$, entropy is $H_2(0.001) \approx 0.0114$ bits, yet any single-symbol Huffman code must assign at least $1$ bit per symbol ($87\times$ overhead)! Arithmetic coding or run-length/block coding is required when $p_{\max} \to 1$.
2. **Non-Prefix Uniquely Decodable Trap**: Codes like $\{\texttt{0}, \texttt{01}\}$ are uniquely decodable (wait until the next $\texttt{0}$ or end of stream), yet require unbounded lookahead (`011111...`); prefix-free codes guarantee instant $O(1)$-lookahead decoding.
3. **Python Correspondence**: Compare entropy, divergence, and coding capacity methods in [`information_and_coding.py`](../information_and_coding.py) and Huffman exercises in [`01-core-tda/greedy/`](../../../../01-core-tda/greedy/README.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`greedy`](../../../../01-core-tda/greedy/README.md) | [`mathematical-foundations`](../../../../00-prerequisites/mathematical-foundations/README.md).
- **Verified References**: Shannon (1948, DOI `10.1002/j.1538-7305.1948.tb01338.x`); Cover & Thomas (2006, *Elements of Information Theory*).
- **Mastery Check**:
  - [ ] Prove $D_{\text{KL}}(P \parallel Q) \ge 0$ via $\ln t \le t - 1$ and deduce $L(C) \ge H(X)$ from Kraft–McMillan.
  - [ ] Prove McMillan's theorem showing that every uniquely decodable code satisfies $\sum 2^{-\ell_i} \le 1$.
  - [ ] Compute the exact redundancy $L(C) - H(X)$ when encoding distribution $P$ using a code optimized for $Q$.
  - [ ] Explain why Arithmetic Coding beats single-symbol Huffman coding by orders of magnitude when $p(0) = 0.999$.
