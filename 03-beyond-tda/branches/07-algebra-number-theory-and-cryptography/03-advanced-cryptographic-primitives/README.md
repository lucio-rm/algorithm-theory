# Sub-Branch 07.3 — Advanced Cryptographic Primitives

> **Parent Branch**: [Algebra, Number Theory and Cryptography](../README.md)  
> **Companion Module**: [`algebra_and_cryptography.py`](../algebra_and_cryptography.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Classical encryption locks data into an opaque box: to compute on it—such as filtering an encrypted medical database or running a neural network—you must first hand over the secret key and decrypt it. **Fully Homomorphic Encryption (FHE)** acts like a sealed glovebox: an untrusted cloud server can evaluate arbitrary additions and multiplications directly on ciphertexts without ever learning the plaintext, returning an encrypted result that only the keyholder can open.

Meanwhile, **Algebraic Circuit Complexity ($\mathbf{VP}$ vs. $\mathbf{VNP}$)** studies the algebraic cost of evaluating multivariate polynomials using only $+$ and $\times$ gates, revealing a striking dichotomy between the matrix Determinant (efficiently computable in $\mathbf{VP}$) and the Permanent ($\mathbf{VNP}$-complete, encoding $\#\mathbf{P}$-hard counting problems).

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $(\text{KeyGen}, \text{Enc}, \text{Dec}, \text{Eval})$ | Homomorphic encryption tuple with public evaluation key $\text{evk}$ and circuit $C$. |
| $\text{SWHE}, \text{FHE}$ | Somewhat Homomorphic (bounded circuit depth) vs. Fully Homomorphic (unbounded depth). |
| $e_1, e_2 \in \mathbb{Z}$ | Ciphertext noise terms ($\lvert e_i \rvert \le B$) masking the secret key in LWE/RLWE ciphertexts. |
| $\mathbf{VP}$ | Family of polynomial sequences $(f_n)$ of $\operatorname{poly}(n)$ degree computable by $\operatorname{poly}(n)$-size $\{+,\times\}$ circuits. |
| $\mathbf{VNP}$ | Family $(g_n(x))$ expressible as $\sum_{w \in \{0,1\}^{m(n)}} f_n(x, w)$ for some $(f_n) \in \mathbf{VP}$. |
| $\det(X),\, \operatorname{perm}(X)$ | Matrix determinant $\sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_i X_{i,\sigma(i)}$ vs. permanent $\sum_{\sigma \in S_n} \prod_i X_{i,\sigma(i)}$. |

- **Correctness of Homomorphic Evaluation**: $\text{Dec}_{\text{sk}}\big(\text{Eval}_{\text{evk}}(C, \text{Enc}_{\text{pk}}(m_1), \dots, \text{Enc}_{\text{pk}}(m_k))\big) = C(m_1, \dots, m_k)$ with overwhelming probability, while $\text{Eval}$ produces compact ciphertexts whose size does not grow with $|C|$.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. LWE Homomorphic Noise Growth & Gentry's Bootstrapping Theorem (2009)
Consider symmetric LWE encryption of bit $m \in \{0, 1\}$ with secret $s \in \mathbb{Z}_q^n$ and odd/even scaling (or LSB encoding $c = (a, b = \langle a, s \rangle + 2e + m \bmod q)$ so $b - \langle a, s \rangle \equiv m + 2e \pmod q$):
- **Homomorphic Addition**: Adding $c_1 + c_2$ yields error $2(e_1 + e_2)$, growing noise *linearly* ($|e_1 + e_2| \le 2B$).
- **Homomorphic Multiplication**: Tensoring two ciphertexts gives quadratic decryption equation $(b_1 - \langle a_1, s \rangle)(b_2 - \langle a_2, s \rangle) \equiv (m_1 + 2e_1)(m_2 + 2e_2) = m_1 m_2 + 2(m_1 e_2 + m_2 e_1 + 2e_1 e_2) \pmod q$. After relinearization (key-switching using $\text{evk}$), the noise magnitude squares: $B_{\text{mult}} \approx B^2$!
- After $L$ levels of multiplication, noise explodes doubly exponentially $B^{2^L}$, corrupting decryption once $|e| \ge q/4$.

**Theorem 3.1 (Gentry's Bootstrapping Theorem, *STOC* 2009).** *If a Somewhat Homomorphic Encryption scheme is **bootstrappable**—meaning it can homomorphically evaluate its own augmented decryption circuit $D_{\text{sk}}(c_1) \odot D_{\text{sk}}(c_2)$ (decryption plus one NAND gate)—and satisfies circular security ($\text{Enc}_{\text{pk}}(\text{sk})$ is IND-CPA secure), then it can be transformed into a Leveled/Fully Homomorphic Encryption scheme for circuits of arbitrary polynomial depth.*

*Proof.* Given a noisy ciphertext $c = \text{Enc}_{\text{pk}}(m)$ near the noise ceiling and the encrypted secret key $\overline{\text{sk}} = \text{Enc}_{\text{pk}}(\text{sk})$:
1. Run $\tilde{c} = \text{Eval}_{\text{evk}}(\text{Dec}_{(\cdot)}(c), \overline{\text{sk}})$: here the *ciphertext bits* of $c$ are hardwired constants, and the *circuit variables* are the bits of $\text{sk}$!
2. By homomorphic correctness, $\tilde{c}$ encrypts $\text{Dec}_{\text{sk}}(c) = m$, **and** its noise depends *only* on the fixed depth of the decryption circuit $\text{Dec}$ plus the fresh initial noise of $\overline{\text{sk}}$—completely erasing all accumulated noise from $c$!
3. If the scheme can evaluate $\text{Dec}$ plus one extra NAND gate before exceeding $q/4$, every gate in an arbitrary circuit can be refreshed immediately via bootstrapping, enabling unbounded computation. $\blacksquare$

### B. Valiant's Algebraic Completeness ($\mathbf{VP}$ vs. $\mathbf{VNP}$)
**Theorem 3.2 (Valiant, 1979).** *Over any field $\mathbb{F}$ with $\operatorname{char}(\mathbb{F}) \neq 2$, the Permanent $\operatorname{perm}_n(X)$ is $\mathbf{VNP}$-complete under polynomial-size p-projections, whereas $\det_n(X) \in \mathbf{VP}$.*

*Proof Idea for $\operatorname{perm} \in \mathbf{VNP}$*: Write $\operatorname{perm}_n(X) = \sum_{e \in \{0,1\}^{n^2}} \left(\prod_{i=1}^n \sum_{j=1}^n e_{ij} X_{ij}\right) \cdot \mathbf{1}[e \text{ is a permutation matrix}]$, or more cleanly, encode permutation constraints $\prod_{i=1}^n \left(\sum_{j=1}^n e_{ij} - 1\right) = 0$ via indicator polynomials over $e \in \{0,1\}^{n^2}$ inside a $\mathbf{VP}$ formula, expressing $\operatorname{perm}_n$ as an exponential hypercube sum over a poly-size circuit. Crucially, the sign flip $(-1)^{\text{sgn}(\sigma)}$ in $\det_n(X)$ allows row-reduction cancellation (Gaussian elimination, or division-free Berkowitz/Csanky $O(\log^2 n)$-depth circuits), whereas the all-positive sum in $\operatorname{perm}_n$ forbids cancellation!

---

## 4. Worked Numerical Trace

Trace **Noise Growth in LWE SWHE** with modulus $q = 101$ and secret $s = 3 \in \mathbb{Z}_{101}$ (decryption succeeds iff $|e_{\text{eff}}| < q/4 \approx 25$):
- Plaintext $m_1 = 1$: pick $a_1 = 17$, small noise $e_1 = 1$.
  $b_1 = (a_1 s + 2 e_1 + m_1) \bmod 101 = (51 + 2 + 1) \bmod 101 = 54$.
  Check decryption: $(b_1 - a_1 s) \bmod 101 = 3 = m_1 + 2(1) \implies 3 \bmod 2 = 1$.
- Plaintext $m_2 = 1$: pick $a_2 = 29$, small noise $e_2 = 2$.
  $b_2 = (87 + 4 + 1) \bmod 101 = 92$.
- **Homomorphic Addition**: $c_+ = (17 + 29, 54 + 92) \bmod 101 = (46, 45)$.
  Check: $(45 - 46\cdot 3) \bmod 101 = (45 - 138) \bmod 101 = -93 \equiv 8 \pmod{101}$. Since $8 = 0 + 2(4)$, $8 \bmod 2 = 0 = 1 \oplus 1$ (effective noise $e_+ = 1 + 2 = 3 \ll 25$).
- **Homomorphic Multiplication Noise**: Evaluating $(m_1 + 2e_1)(m_2 + 2e_2) = (1 + 2)(1 + 4) = 15 = 1 + 2(7)$: effective noise jumped from $(1, 2)$ to $e_\times = m_1 e_2 + m_2 e_1 + 2 e_1 e_2 = 2 + 1 + 4 = 7$! Repeating one more multiplication with $e = 7$ would yield $e_{\text{new}} \approx 2(7)^2 = 98 > 25$, overflowing $\pm q/2$ and corrupting the bit unless **modulus switching** or **bootstrapping** resets noise!

---

## 5. Complexity Comparison Table

| Primitive / Problem | Algebraic / Cryptographic Mechanism | Complexity / Noise Scaling | Key Barrier |
| :--- | :--- | :--- | :--- |
| **SWHE (BFV / BGV / CKKS)** | RLWE + Modulus Switching | Multiplicative depth $L$, noise $O(B \cdot n^L)$ | Noise explosion $> q/2$ |
| **FHE with Bootstrapping** | Homomorphic `Dec` + Ring-GSW / TFHE | $\sim$ms per bootstrapped gate (TFHE) | Circular security assumption |
| **Determinant ($\det_n$)** | Berkowitz / Gaussian elimination | $\mathbf{VP}$ ($O(n^3)$ or $\text{NC}^2$ algebraic) | Subtraction enables cancellation |
| **Permanent ($\operatorname{perm}_n$)** | Ryser inclusion–exclusion | $O(n 2^n)$ exact ($\mathbf{VNP}$-complete) | $\mathbf{VP} \stackrel{?}{=} \mathbf{VNP}$ open |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Precision / Scaling Overflow in CKKS**: Unlike exact integer FHE (BFV/BGV), CKKS encodes real vectors with fixed-point scaling $\Delta$; failing to rescale after multiplication causes $\Delta^2$ overflow, and Li–Micciancio (2021) showed naive CKKS decryption outputs leak the secret key unless noise-flooding post-processing is applied.
2. **Non-Compactness Trap**: Returning all intermediate ciphertexts or decrypting server-side violates FHE's compactness requirement ($|\text{Eval}(C, c)| = \operatorname{poly}(\lambda)$, independent of $|C|$).
3. **Python Correspondence**: Experiment with the LWE encryption and noise-budget mechanics in `LearningWithErrorsToy` inside [`algebra_and_cryptography.py`](../algebra_and_cryptography.py) and [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`proof-complexity-and-verifiable-computation`](../../10-proof-complexity-and-verifiable-computation/README.md) | [`reductions-and-complexity`](../../../../01-core-tda/reductions-and-complexity/README.md).
- **Verified References**: Gentry (2009, *STOC* / Stanford PhD); Valiant (1979, *Theor. Comput. Sci.*); Regev (2009, DOI `10.1145/1568318.1568324`).
- **Mastery Check**:
  - [ ] Explain why LWE ciphertext multiplication squares noise while addition only adds noise linearly.
  - [ ] Walk through Gentry's bootstrapping trick and explain why $\text{Dec}_{\text{sk}}(c)$ must have shallow multiplicative depth.
  - [ ] Explain the role of circular security ($\text{Enc}_{\text{pk}}(\text{sk})$) in unbounded FHE.
  - [ ] Contrast $\det_n \in \mathbf{VP}$ against $\operatorname{perm}_n$ being $\mathbf{VNP}$-complete.
