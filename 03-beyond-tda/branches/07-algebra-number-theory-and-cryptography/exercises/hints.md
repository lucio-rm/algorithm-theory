# Algebra, Number Theory & Cryptography — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/07-algebra-number-theory-and-cryptography`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Extended Euclidean Algorithm and Chinese Remainder Theorem
- **Tier 1 (Conceptual Clue)**: The Extended Euclidean Algorithm tracks quotients $q = \lfloor a / b \rfloor$ and maintains linear combinations $r_k = a x_k + b y_k$. The Chinese Remainder Theorem combines solutions using orthogonal basis elements $M_i = M / m_i$.
- **Tier 2 (Structural / Decomposition Clue)**: For modular inverse $17 x \equiv 1 \pmod{43}$, solve $17 x + 43 y = 1$ using Euclid's algorithm. For CRT with moduli $3, 5, 7$: compute $M = 105$, $M_1 = 35$, $M_2 = 21$, $M_3 = 15$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Find inverses: $35 \equiv 2 \pmod 3 \implies 2 \cdot 2 \equiv 1 \pmod 3 \implies y_1 = 2$. Next $21 \equiv 1 \pmod 5 \implies y_2 = 1$. Next $15 \equiv 1 \pmod 7 \implies y_3 = 1$. Then $x = \sum a_i M_i y_i = 2(35)(2) + 3(21)(1) + 2(15)(1) = 140 + 63 + 30 = 233 \equiv 23 \pmod{105}$.

---

## Hints for Exercise 2: Miller-Rabin Primality Testing & Error Analysis
- **Tier 1 (Conceptual Clue)**: If $p$ is prime, Fermat's Little Theorem states $a^{p-1} \equiv 1 \pmod p$. Taking repeated square roots of $a^{n-1} = a^{2^s d}$ must hit $-1$ before collapsing to $+1$, unless $a^d \equiv 1 \pmod p$.
- **Tier 2 (Structural / Decomposition Clue)**: In a field $\mathbb{Z}/p\mathbb{Z}$, the only square roots of $1$ are $+1$ and $-1$. In a composite ring $\mathbb{Z}/n\mathbb{Z}$ with multiple prime factors, there are non-trivial square roots of unity (e.g. $4^2 = 16 \equiv 1 \pmod{15}$ but $4 \not\equiv \pm 1$).
- **Tier 3 (Algorithmic / Analytical Clue)**: For $n = 561$, $n - 1 = 560 = 2^4 \cdot 35$. Try base $a = 2$. Compute $2^{35} \pmod{561} = 263 \not\equiv \pm 1$. Next $263^2 \equiv 166$, $166^2 \equiv 67$, $67^2 \equiv 1$. Notice that $67^2 \equiv 1 \pmod{561}$ but $67 \not\equiv -1 \pmod{561}$! Thus 67 is a non-trivial square root of 1, refuting primality.

---

## Hints for Exercise 3: Lenstra-Lenstra-Lovász (LLL) Lattice Basis Reduction
- **Tier 1 (Conceptual Clue)**: Gram-Schmidt orthogonalization produces orthogonal vectors $b_i^*$ with real coefficients. LLL rounds these coefficients to integers, creating nearly orthogonal integer basis vectors.
- **Tier 2 (Structural / Decomposition Clue)**: Size-reduction subtracts $\lfloor \mu_{i, j} \rceil b_j$ from $b_i$ so that $|\mu_{i, j}| \le 1/2$. The Lovász condition checks whether swapping $b_{k-1}$ and $b_k$ would substantially decrease the length of $b_{k-1}^*$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In `algebra_and_cryptography.py`, `LLLBasisReduction` implements exact rational reduction with parameter $\delta = 3/4$. When $\delta \|b_{k-1}^*\|^2 > \|b_k^*\|^2 + \mu_{k, k-1}^2 \|b_{k-1}^*\|^2$, swap vectors $b_{k-1}$ and $b_k$ and backtrack $k \leftarrow \max(1, k - 1)$.

---

## Hints for Exercise 4: Babai's Nearest-Plane Algorithm for Closest Vector Problem (CVP)
- **Tier 1 (Conceptual Clue)**: Babai's nearest plane algorithm operates recursively from the highest dimension down, projecting target $t$ onto parallel lattice hyperplanes.
- **Tier 2 (Structural / Decomposition Clue)**: At step $k$, let $c = \lfloor \frac{\langle t, b_k^* \rangle}{\|b_k^*\|^2} \rceil$. Shift target $t \leftarrow t - c b_k$.
- **Tier 3 (Algorithmic / Analytical Clue)**: The accumulated rounding error in dimension $i$ is at most $\frac{1}{2} \|b_i^*\|$. Summing squares over all dimensions gives $\|t - v\|_2^2 \le \frac{1}{4} \sum_{i=0}^{n-1} \|b_i^*\|_2^2$.

---

## Hints for Exercise 5: Learning With Errors (LWE) Public Key Encryption
- **Tier 1 (Conceptual Clue)**: Finding an approximate solution to $A s \approx b \pmod q$ is easy with Gaussian elimination if there is no error ($e=0$), but is conjectured to be exponentially hard even for quantum computers when small noise $e$ is injected.
- **Tier 2 (Structural / Decomposition Clue)**: When decrypting, compute $v - s^T u = (b^T r + m \lfloor q/2 \rfloor) - s^T (A^T r) = (A s + e)^T r + m \lfloor q/2 \rfloor - s^T A^T r = m \lfloor q/2 \rfloor + e^T r \pmod q$.
- **Tier 3 (Algorithmic / Analytical Clue)**: The total error is the dot product $e^T r = \sum_i e_i r_i$. If each $|e_i| \le B$ and $r \in \{0, 1\}^m$, then $|e^T r| \le m B$. If $m B < q/4$, rounding to the nearest multiple of $q/2$ perfectly distinguishes $m = 0$ (near 0) from $m = 1$ (near $q/2$).

---

## Hints for Exercise 6: Fully Homomorphic Encryption (FHE): BGV Noise Growth
- **Tier 1 (Conceptual Clue)**: Homomorphic addition adds noise: $e_1 + e_2$. Homomorphic multiplication multiplies noise: $e_1 e_2$. Quadratic growth quickly overflows $q/4$.
- **Tier 2 (Structural / Decomposition Clue)**: Modulus switching scales down both the ciphertext and the noise by a factor $p/q < 1$: $c' = \lfloor \frac{p}{q} c \rceil \implies e' \approx \frac{p}{q} e$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Ensure $c' \equiv c \pmod 2$ so that the plaintext bit $m$ (encoded modulo 2) is perfectly preserved during modulus reduction.

---

## Hints for Exercise 7: Quantum Hardness of Ideal Lattice Problems
- **Tier 1 (Conceptual Clue)**: An ideal in $\mathbb{Z}[x]/\langle x^n + 1 \rangle$ has additional algebraic symmetry: if $v(x)$ is in the lattice, so is $x \cdot v(x) \bmod (x^n + 1)$.
- **Tier 2 (Structural / Decomposition Clue)**: For principal ideals generated by a single element $g$, $I = \langle g \rangle$, the logarithm of generators forms a lattice isomorphic to the Dirichlet Unit Lattice of the number field.
- **Tier 3 (Algorithmic / Analytical Clue)**: Biasse and Song use the Quantum Continuous Hidden Subgroup Problem (HSP) to find the unit lattice and shortest generator in quantum polynomial time. However, general Ring-LWE instances do not reveal principal ideal structure, preserving quantum hardness.
