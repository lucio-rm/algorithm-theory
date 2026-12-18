# Sub-Branch 08.2 — Channel Coding and Capacity

> **Parent Branch**: [Information Theory and Coding](../README.md)  
> **Companion Module**: [`information_and_coding.py`](../information_and_coding.py) (`BlahutArimotoCapacity`, `PolarCodeEngine`, `LDPCDecoder`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Sending raw bits through a noisy wireless link or SSD flash cell flips $0 \leftrightarrow 1$ or erases bits entirely. Simply repeating every bit $3$ times cuts the error rate only at the cost of slashing throughput to $1/3$, and pushing error arbitrarily close to zero via repetition drives the transmission rate all the way down to $0$!

Shannon's **Noisy-Channel Coding Theorem** revealed an astonishing threshold: every noisy channel possesses a sharp positive **channel capacity** $C > 0$ (bits per channel use). At any rate $R < C$, carefully structured algebraic or sparse-graph codes (**LDPC** and **Polar Codes**) drive error probability exponentially toward zero, whereas above $C$ reliable communication is mathematically impossible.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $W(y \mid x)$ | Discrete memoryless channel (DMC) transition matrix from input $x \in \mathcal{X}$ to output $y \in \mathcal{Y}$. |
| $C = \max_{p(x)} I(X; Y)$ | Shannon channel capacity (bits per channel use). |
| $[n, k, d]$ | Binary linear block code of blocklength $n$, dimension $k$ (rate $R = k/n$), and minimum Hamming distance $d$. |
| $G \in \mathbb{F}_2^{k \times n},\, H \in \mathbb{F}_2^{(n-k) \times n}$ | Generator matrix ($c = m G$) and parity-check matrix ($H G^T = 0$). |
| $s = H r^T \in \mathbb{F}_2^{n-k}$ | Error syndrome of received word $r = c \oplus e$ ($s = H e^T$). |
| $G_N = B_N F^{\otimes n}$ | Arıkan $N = 2^n$ polar transform with kernel $F = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ and bit-reversal $B_N$. |
| $Z(W)$ | Bhattacharyya reliability parameter $\sum_{y \in \mathcal{Y}} \sqrt{W(y \mid 0) W(y \mid 1)} \in [0, 1]$. |

- **Capacity Computation (Blahut–Arimoto)**: Maximize $I(X; Y) = \sum_{x, y} p(x) W(y \mid x) \log_2 \frac{W(y \mid x)}{\sum_{x'} p(x') W(y \mid x')}$ over $p \in \Delta(\mathcal{X})$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Hamming Bound & Syndrome Decoding Correctness
**Proposition 3.1 (Error Correction Capability & Hamming Sphere-Packing Bound).** *A binary linear code $[n, k, d]$ can correct all error patterns of weight up to $t = \lfloor (d - 1)/2 \rfloor$, and any code correcting $t$ errors must satisfy $2^{n-k} \ge \sum_{i=0}^t \binom{n}{i}$.*

*Proof.*
1. Every valid codeword $c \in \mathcal{C}$ satisfies $H c^T = 0$. When $r = c \oplus e$ arrives, $s = H r^T = H c^T \oplus H e^T = H e^T$ depends *only* on the error vector $e$.
2. Suppose two distinct error vectors $e_1 \neq e_2$ of weight $\le t$ produced the same syndrome: $H e_1^T = H e_2^T \implies H(e_1 \oplus e_2)^T = 0$. Then $e_1 \oplus e_2 \in \mathcal{C} \setminus \{0\}$, so $\operatorname{wt}(e_1 \oplus e_2) \le \operatorname{wt}(e_1) + \operatorname{wt}(e_2) \le 2t \le d - 1 < d$, contradicting minimum distance $d$!
3. Therefore, all $\sum_{i=0}^t \binom{n}{i}$ error vectors of weight $\le t$ map to **distinct** syndromes in $\mathbb{F}_2^{n-k}$, forcing $2^{n-k} \ge \sum_{i=0}^t \binom{n}{i}$. (Codes achieving equality, such as $[7, 4, 3]$ Hamming, are **perfect codes**!) $\blacksquare$

### B. Arıkan's Channel Polarization Theorem (2009)
Combine two independent copies of a binary-input DMC $W$ via $(U_1, U_2) \mapsto (X_1 = U_1 \oplus U_2, X_2 = U_2)$ (i.e., $F = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$), producing synthetic channels $W^- : U_1 \mapsto (Y_1, Y_2)$ (before knowing $U_1$) and $W^+ : U_2 \mapsto (Y_1, Y_2, U_1)$ (genie-aided by $U_1$).

**Theorem 3.2 (Conservation & Polarization — Arıkan, 2009).**
1. *Mutual Information Conservation*: $I(W^-) + I(W^+) = 2 I(W)$, with $I(W^-) \le I(W) \le I(W^+)$.
2. *Bhattacharyya Evolution*: $Z(W^+) = Z(W)^2$, and $Z(W^-) \le 2 Z(W) - Z(W)^2$ (with equality for Binary Erasure Channels $\text{BEC}(\varepsilon)$!).
3. *Polarization Limit*: Iterating the transform $N = 2^n$ times drives the fraction of synthetic channels $W_N^{(i)}$ with $Z(W_N^{(i)}) < 2^{-N^\beta}$ ($\beta < 1/2$) directly to $I(W)$ as $N \to \infty$!

*Proof of Conservation & BEC Polarization.*
1. Because $(U_1, U_2) \leftrightarrow (X_1, X_2)$ is an invertible bijection over $\mathbb{F}_2^2$, the Chain Rule of Mutual Information yields:
   $$2 I(W) = I(X_1, X_2; Y_1, Y_2) = I(U_1, U_2; Y_1, Y_2) = \underbrace{I(U_1; Y_1, Y_2)}_{I(W^-)} + \underbrace{I(U_2; Y_1, Y_2, U_1)}_{I(W^+)},$$
   using independence of $U_1, U_2$ ($I(U_2; U_1) = 0$). Since $U_1 = X_1 \oplus X_2$ loses side information compared to $(X_1, X_2)$, $I(W^+) \ge I(X_2; Y_2) = I(W) \ge I(W^-)$.
2. On $\text{BEC}(\varepsilon)$ (erasure probability $\varepsilon$, capacity $C = 1 - \varepsilon$):
   - $U_1 = X_1 \oplus X_2$ is recovered iff **neither** $Y_1$ nor $Y_2$ is erased, so erasure prob of $W^-$ is $1 - (1-\varepsilon)^2 = 2\varepsilon - \varepsilon^2$.
   - Given $U_1$, $U_2 = X_2$ and $X_1 = U_1 \oplus U_2$ are both known iff **at least one** of $Y_1, Y_2$ survives, so erasure prob of $W^+$ is $\varepsilon^2$.
   Because $f(\varepsilon) = \varepsilon(1-\varepsilon)$ is strictly positive on $(0, 1)$, the martingale $Z_n$ converges almost surely to $\{0, 1\}$, polarizing channels into noise-free ($Z \to 0$) and useless ($Z \to 1$)! $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Perfect $[7, 4, 3]$ Hamming Syndrome Decoding**:
   Using the Hamming parity-check matrix $H$ whose $j$-th column is the 3-bit binary representation of $j \in \{1,\dots,7\}$:
   $$H = \begin{pmatrix} 0 & 0 & 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 1 & 0 & 1 \end{pmatrix}.$$
   - Suppose codeword $c = (0,0,0,0,0,0,0)$ is transmitted and bit $6$ flips ($e = (0,0,0,0,0,1,0)$), arriving as $r = (0,0,0,0,0,1,0)$.
   - Syndrome: $s = H r^T = (1, 1, 0)^T$, which is binary $110_2 = 6$, pointing immediately to position $6$! Flipping bit $6$ recovers $c$.
   - Sphere-packing check: $2^{7-4} = 8 = 1 + \binom{7}{1} = 8$ (perfect code!).
2. **Arıkan Polar Transform ($N = 4$) on $\text{BEC}(0.5)$**:
   - Initial channel: $\varepsilon = 0.5$, capacity $C = 1 - 0.5 = 0.5$.
   - Level 1 ($N = 2$): $\varepsilon^- = 2(0.5) - 0.5^2 = 0.75$ ($C^- = 0.25$); $\varepsilon^+ = 0.5^2 = 0.25$ ($C^+ = 0.75$). Sum of capacities: $0.25 + 0.75 = 1.0 = 2C$.
   - Level 2 ($N = 4$): Applying $(-, +)$ to $\varepsilon^- = 0.75$ and $\varepsilon^+ = 0.25$ gives four synthetic erasure probabilities:
     - $W^{--}$: $2(0.75) - 0.75^2 = 0.9375$ ($C = 0.0625$, frozen!)
     - $W^{-+}$: $0.75^2 = 0.5625$ ($C = 0.4375$, frozen for rate $1/2$)
     - $W^{+-}$: $2(0.25) - 0.25^2 = 0.4375$ ($C = 0.5625$, information bit!)
     - $W^{++}$: $0.25^2 = 0.0625$ ($C = 0.9375$, information bit!)
   Notice $W^{++}$ already dropped from $50\%$ erasure to $6.25\%$ erasure in just $N = 4$!

---

## 5. Complexity Comparison Table

| Code Family | Rate & Distance / Capacity | Decoding Algorithm | Decoding Time Complexity |
| :--- | :--- | :--- | :--- |
| **Hamming $[2^m - 1, 2^m - 1 - m, 3]$** | Perfect single-error code | Syndrome table lookup | $O(n)$ |
| **Reed–Solomon $[n, k, n-k+1]_q$** | MDS optimal distance (field $q \ge n$) | Berlekamp–Massey | $O(n^2)$ (or $\tilde{O}(n)$ FFT) |
| **LDPC Codes** | Approaches Shannon $C$ empirically | Belief Propagation (Sum-Product) | $O(n \cdot \text{iters})$ linear |
| **Polar Codes (Arıkan 2009)** | **Provably** achieves symmetric $C$ | Successive Cancellation (List) | $O(N \log N)$ ($O(L N \log N)$) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Trapping Sets & Short Cycles in LDPC**: Standard Belief Propagation is exact only on cycle-free trees; short $4$-cycles in Tanner graphs create positive feedback loops that stall LLR convergence into error floors.
2. **Double-Error Failure in Hamming**: If $2$ errors strike a $[7, 4, 3]$ Hamming codeword (say positions $1$ and $2$), syndrome $H(e_1 \oplus e_2)^T = 001_2 \oplus 010_2 = 011_2 = 3$ falsely "corrects" position $3$, producing a weight-$3$ undetected error!
3. **Python Implementation Walkthrough ([`information_and_coding.py`](../information_and_coding.py))**:
   - `BlahutArimotoCapacity`: Alternating convex optimization computing exact Shannon capacity $C = \max_p I(X; Y)$ for arbitrary DMC transition matrices.
   - `PolarCodeEngine` & `LDPCDecoder`: Full polar encoding/SC-decoding and iterative LLR belief propagation on sparse Tanner graphs.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`quantum-information-and-error-correction`](../../04-quantum-computation-and-information/02-quantum-information-and-error-correction/README.md) | [`mcmc-sampling-and-mixing-times`](../../11-statistical-physics-and-random-structures/02-mcmc-sampling-and-mixing-times/README.md).
- **Verified References**: Shannon (1948, DOI `10.1002/j.1538-7305.1948.tb01338.x`); Arıkan (2009, *IEEE Trans. Inf. Theory*).
- **Mastery Check**:
  - [ ] Prove the Hamming Sphere-Packing bound from syndrome uniqueness on balls of radius $t$.
  - [ ] Prove $I(W^-) + I(W^+) = 2 I(W)$ using the Chain Rule of Mutual Information.
  - [ ] Compute the $N = 4$ BEC polarization erasure probabilities and verify total capacity conservation.
  - [ ] Explain why Belief Propagation fails on Tanner graphs with $4$-cycles and how Blahut–Arimoto computes $C$.
