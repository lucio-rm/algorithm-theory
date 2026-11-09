# Algebra, Number Theory & Cryptography — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/07-algebra-number-theory-and-cryptography`  
**Companion Implementation**: `../algebra_and_cryptography.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Extended Euclidean Algorithm and Chinese Remainder Theorem
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace the Extended Euclidean Algorithm to compute modular inverses and solve a simultaneous system of linear congruences via the Chinese Remainder Theorem (CRT).
- **Audit Criteria**: Quotient-remainder division steps, Bézout coefficients $a x + b y = \gcd(a, b)$, and exact integer CRT reconstruction.
- **Statement**:
  1. Use the Extended Euclidean Algorithm to compute $g = \gcd(240, 46)$ and find integers $x, y$ such that $240 x + 46 y = g$.
  2. Compute the modular inverse of $17$ modulo $43$ (i.e. find $x \in \{1, \dots, 42\}$ such that $17 x \equiv 1 \pmod{43}$).
  3. Solve the system of simultaneous congruences:
     $$x \equiv 2 \pmod 3, \quad x \equiv 3 \pmod 5, \quad x \equiv 2 \pmod 7$$
     Find the unique integer solution $x$ modulo $105 = 3 \cdot 5 \cdot 7$.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Miller-Rabin Primality Testing & Error Analysis
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the Miller-Rabin randomized primality test, trace witness detection for Carmichael numbers, and prove the $(1/4)^k$ upper bound on the error probability.
- **Audit Criteria**: Factorization $n - 1 = 2^s \cdot d$ with $d$ odd, modular exponentiation sequence $a^d, a^{2d}, \dots, a^{2^{s-1} d} \pmod n$, nontrivial square roots of unity, and AKS comparison.
- **Statement**:
  Let $n > 2$ be an odd integer with $n - 1 = 2^s \cdot d$ where $d$ is odd.
  A base $a \in \{2, \dots, n-2\}$ is a Miller-Rabin witness to the compositeness of $n$ if:
  $$a^d \not\equiv 1 \pmod n \quad \text{and} \quad a^{2^r d} \not\equiv -1 \pmod n \quad \text{for all } r \in \{0, 1, \dots, s-1\}$$
  1. Prove that if $n$ is prime, then no base $a$ is a witness (Fermat's Little Theorem and the fact that $x^2 \equiv 1 \pmod p \implies x \equiv \pm 1 \pmod p$).
  2. Prove that if $n$ is composite, at least $3/4$ of all bases $a \in (\mathbb{Z}/n\mathbb{Z})^*$ are witnesses (Rabin's Theorem).
  3. Verify that the Carmichael number $n = 561 = 3 \cdot 11 \cdot 17$ (which fools the Fermat primality test for all coprime bases) is easily detected as composite by Miller-Rabin.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Lenstra-Lenstra-Lovász (LLL) Lattice Basis Reduction
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the Gram-Schmidt orthogonalization over $\mathbb{Q}$, define the size-reduction and Lovász conditions for an LLL-reduced basis, and prove the Shortest Vector Problem (SVP) approximation bound.
- **Audit Criteria**: Rational Gram-Schmidt vectors $b_i^*$ and projection coefficients $\mu_{i, j} = \frac{\langle b_i, b_j^* \rangle}{\|b_j^*\|^2}$, Lovász condition $\delta \|b_{k-1}^*\|^2 \le \|b_k^* + \mu_{k, k-1} b_{k-1}^*\|^2$, and SVP bound $\|b_0\| \le 2^{(n-1)/2} \lambda_1(\Lambda)$.
- **Statement**:
  Let $\Lambda \subset \mathbb{R}^n$ be a lattice with basis $B = [b_0, \dots, b_{n-1}]$. Let $b_i^*$ be its Gram-Schmidt orthogonalization.
  A basis is $(\delta)$-LLL reduced (with $1/4 < \delta < 1$) if:
  - *Size-reduced*: $|\mu_{i, j}| \le 1/2$ for all $0 \le j < i < n$.
  - *Lovász condition*: $\delta \|b_{k-1}^*\|^2 \le \|b_k^*\|^2 + \mu_{k, k-1}^2 \|b_{k-1}^*\|^2$ for all $1 \le k < n$.
  1. Prove that in an LLL-reduced basis, $\|b_{k}^*\|^2 \ge (\delta - 1/4) \|b_{k-1}^*\|^2$.
  2. Deduce that for $\delta = 3/4$, $\|b_0\| \le 2^{(n-1)/2} \lambda_1(\Lambda)$ where $\lambda_1(\Lambda)$ is the length of the shortest non-zero lattice vector.
  3. Implement LLL basis reduction in Python using exact rational arithmetic (`fractions.Fraction`) and reduce a 3-dimensional lattice basis.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Babai's Nearest-Plane Algorithm for Closest Vector Problem (CVP)
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement Babai's (1986) Nearest-Plane algorithm using an LLL-reduced basis to solve the approximate Closest Vector Problem (CVP), and prove its approximation guarantee.
- **Audit Criteria**: Successive projection onto affine hyperplanes $\Lambda_{k-1} + c b_{k-1}$, rounding coefficient $c = \lfloor \mu_k + 1/2 \rceil$, and distance bound $\text{dist}(t, \Lambda) \le 2^{n/2} \text{dist}(t, \Lambda)$.
- **Statement**:
  Given target vector $t \in \mathbb{R}^n$ and an LLL-reduced basis $B = [b_0, \dots, b_{n-1}]$:
  1. Formulate Babai's Nearest-Plane algorithm: starting from $k = n-1$ down to $0$, project $t$ along $b_k^*$ to find the closest lattice hyperplane, subtract $c_k b_k$, and recurse.
  2. Prove that the distance from $t$ to Babai's returned lattice point $v$ satisfies:
     $$\|t - v\|_2^2 \le \frac{1}{4} \sum_{i=0}^{n-1} \|b_i^*\|_2^2$$
  3. Implement Babai's nearest plane algorithm in Python and verify that it finds the closest lattice point for a target vector in $\mathbb{R}^3$.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Learning With Errors (LWE) Public Key Encryption & Correctness
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the Learning With Errors (LWE) problem (Regev 2005), analyze decryption correctness under bounded discrete Gaussian noise, and prove semantic security under the Decision-LWE hardness assumption.
- **Audit Criteria**: Secret $s \in \mathbb{Z}_q^n$, public matrix $A \in \mathbb{Z}_q^{m \times n}$, error vector $e \in \mathbb{Z}_q^m$, ciphertext $(u, v) = (A^T r, b^T r + \lfloor q/2 \rfloor m)$, and noise tolerance bound $|e_{\text{total}}| < q/4$.
- **Statement**:
  In Regev's LWE cryptosystem with modulus $q$, dimension $n$, and sample count $m$:
  - Secret key: $s \leftarrow \mathbb{Z}_q^n$.
  - Public key: $(A, b = A s + e \bmod q)$ where $A \leftarrow \mathbb{Z}_q^{m \times n}$ and $e \leftarrow \chi^m$ with $|e_i| \le B$.
  To encrypt a bit $m \in \{0, 1\}$: sample random $r \leftarrow \{0, 1\}^m$, set $u = A^T r \bmod q$ and $v = b^T r + m \lfloor q/2 \rfloor \bmod q$.
  1. Decryption computes $v - s^T u \bmod q$. Show that:
     $$v - s^T u = m \left\lfloor \frac{q}{2} \right\rfloor + e^T r \pmod q$$
  2. Prove that decryption is $100\%$ correct provided the accumulated noise satisfies $|e^T r| < \frac{q}{4}$.
  3. State Regev's theorem reducing the worst-case Shortest Independent Vector Problem ($\text{SIVP}_{\tilde{O}(n/\epsilon)}$) to the average-case Decision-LWE problem.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Fully Homomorphic Encryption (FHE): BGV Noise Growth & Modulus Switching
- **Difficulty**: `Level 5`
- **Problem Focus**: Analyze noise growth under homomorphic multiplication in the Brakerski-Gentry-Vaikuntanathan (BGV 2012) leveled FHE scheme, and prove how modulus switching reduces noise without bootstrapping.
- **Audit Criteria**: Ciphertext format $c = (c_0, c_1)$ with $c_0 + c_1 s = m + 2 e \pmod q$, tensor product multiplication noise $O(B^2)$, modulus switching transform $c' = \lfloor \frac{p}{q} c \rceil$, and noise reduction $e' \approx \frac{p}{q} e$.
- **Statement**:
  In BGV encryption, a ciphertext encrypting message $m \in \{0, 1\}$ under secret $s$ satisfies:
  $$c_0 + c_1 s = m + 2 e \pmod q$$
  where $e$ is the noise term and $|e| \le B \ll q$.
  1. Compute the raw homomorphic product of two ciphertexts $c^{(1)}$ and $c^{(2)}$. Show that the resulting ciphertext decrypts with respect to key $(1, s, s^2)$ and has noise roughly $2 e_1 e_2 + m_1 e_2 + m_2 e_1 = O(B^2)$ (quadratic noise growth).
  2. Let $p < q$ be a smaller modulus. Define the scaled ciphertext $c' = \text{round}\left(\frac{p}{q} c\right)$. Prove that:
     $$c_0' + c_1' s \equiv m + 2 e' \pmod p \quad \text{where } |e'| \le \frac{p}{q} |e| + O(\|s\|)$$
  3. Deduce that modulus switching reduces noise by a factor of $p/q$, allowing multiple levels of homomorphic multiplication before requiring Gentry's bootstrapping.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Quantum Hardness of Ideal Lattice Problems vs General Lattices
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the computational gap between general lattice problems ($\text{SVP}_n$, GapSVP) and ideal lattice problems (Ideal-SVP, Ring-LWE), focusing on quantum polynomial-time algorithms for Principal Ideal Lattices (Biasse & Song 2016, Peikert 2016).
- **Audit Criteria**: Ring $\mathcal{R} = \mathbb{Z}[x]/\langle x^n + 1 \rangle$, ideal lattices, Unit Group computation in number fields, Biasse-Song quantum algorithm for Principal Ideal SVP with sub-exponential approximation factors, and open questions for Ring-LWE.
- **Statement**:
  Ideal lattices correspond to ideals $I \trianglelefteq \mathcal{R} = \mathbb{Z}[x]/\langle x^n + 1 \rangle$ mapped to $\mathbb{R}^n$ via the canonical embedding.
  1. Contrast standard LWE (with general matrices $A \in \mathbb{Z}_q^{m \times n}$) with Ring-LWE (where $A$ represents multiplication by ring elements, reducing key size from $O(n^2)$ to $O(n)$).
  2. Explain the quantum attack of Biasse and Song (SODA 2016) that solves the Shortest Vector Problem on *Principal* Ideal Lattices with sub-exponential approximation factor $2^{\tilde{O}(\sqrt{n})}$ in quantum polynomial time by computing the Dirichlet unit lattice.
  3. Detail why the Biasse-Song quantum attack fails to break Ring-LWE or general non-principal ideal lattices, and formulate the open research conjecture regarding whether Ring-LWE is strictly easier than standard LWE.
  4. Write a Python simulator verifying the algebraic ring multiplication in $\mathbb{Z}_q[x]/\langle x^4 + 1 \rangle$ and checking the norm distortion under the canonical embedding.
