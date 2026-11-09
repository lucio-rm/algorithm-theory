# Algebra, Number Theory & Cryptography — Complete Solutions (`solutions.md`)

**Branch**: `03-beyond-tda/branches/07-algebra-number-theory-and-cryptography`  
**Problem Set**: [`problems.md`](problems.md)  
**Distribution**: Complete step-by-step mathematical proofs, complexity analyses, and Python verifications for all 7 problems across Levels 0–6.

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Solution 1: Extended Euclidean Algorithm and Chinese Remainder Theorem
- **Difficulty Tier**: `Level 0`
- **Verification Criterion**: Extended Euclidean Bézout coefficients, modular inverse computation, and simultaneous congruence solution via CRT.

#### 1. Mathematical Derivation & Proof
**Part 1: Extended Euclidean Algorithm on $(240, 46)$**:
- $240 = 5 \cdot 46 + 10$
- $46 = 4 \cdot 10 + 6$
- $10 = 1 \cdot 6 + 4$
- $6 = 1 \cdot 4 + 2$
- $4 = 2 \cdot 2 + 0 \implies \gcd(240, 46) = 2$.

Backward substitution for Bézout identity:
- $2 = 6 - 1 \cdot 4$
- $2 = 6 - 1 \cdot (10 - 1 \cdot 6) = 2 \cdot 6 - 1 \cdot 10$
- $2 = 2 \cdot (46 - 4 \cdot 10) - 1 \cdot 10 = 2 \cdot 46 - 9 \cdot 10$
- $2 = 2 \cdot 46 - 9 \cdot (240 - 5 \cdot 46) = -9 \cdot 240 + 47 \cdot 46$.
Check: $-9(240) + 47(46) = -2160 + 2162 = 2$.
Thus $(x, y) = (-9, 47)$ and $g = 2$.

**Part 2: Modular Inverse of $17$ modulo $43$**:
- $43 = 2 \cdot 17 + 9$
- $17 = 1 \cdot 9 + 8$
- $9 = 1 \cdot 8 + 1 \implies 1 = 9 - 1 \cdot 8$
- $1 = 9 - 1 \cdot (17 - 9) = 2 \cdot 9 - 1 \cdot 17$
- $1 = 2 \cdot (43 - 2 \cdot 17) - 17 = 2 \cdot 43 - 5 \cdot 17$.
Taking modulo 43:
$$-5 \cdot 17 \equiv 1 \pmod{43} \implies x \equiv -5 \equiv 38 \pmod{43}$$
Check: $17 \cdot 38 = 646 = 15 \cdot 43 + 1 \equiv 1 \pmod{43}$.

**Part 3: Chinese Remainder Theorem System**:
$$x \equiv 2 \pmod 3, \quad x \equiv 3 \pmod 5, \quad x \equiv 2 \pmod 7$$
Moduli are pairwise coprime: $m_1 = 3, m_2 = 5, m_3 = 7$.
Total modulus $M = 3 \cdot 5 \cdot 7 = 105$.
- $M_1 = 105 / 3 = 35$. We solve $35 y_1 \equiv 1 \pmod 3 \iff 2 y_1 \equiv 1 \pmod 3 \implies y_1 = 2$.
- $M_2 = 105 / 5 = 21$. We solve $21 y_2 \equiv 1 \pmod 5 \iff 1 y_2 \equiv 1 \pmod 5 \implies y_2 = 1$.
- $M_3 = 105 / 7 = 15$. We solve $15 y_3 \equiv 1 \pmod 7 \iff 1 y_3 \equiv 1 \pmod 7 \implies y_3 = 1$.

Assembling the unique solution modulo 105:
$$x \equiv a_1 M_1 y_1 + a_2 M_2 y_2 + a_3 M_3 y_3 \pmod{105}$$
$$x = 2(35)(2) + 3(21)(1) + 2(15)(1) = 140 + 63 + 30 = 233$$
$$x \equiv 233 \equiv 23 \pmod{105}$$
Verification:
- $23 = 7 \cdot 3 + 2 \equiv 2 \pmod 3$
- $23 = 4 \cdot 5 + 3 \equiv 3 \pmod 5$
- $23 = 3 \cdot 7 + 2 \equiv 2 \pmod 7$
All congruences hold simultaneously.

#### 2. Complexity Analysis
- **Time Complexity**: Extended Euclidean Algorithm takes $O(\log(\min(a, b)))$ division steps. CRT for $k$ moduli takes $O(k \log M)$ operations.
- **Space Complexity**: $\Theta(k)$ memory.

#### 3. Verification & Trace Implementation
```python
def solution_extended_euclid_crt():
    # 1. Extended GCD(240, 46)
    def egcd(a, b):
        if b == 0:
            return a, 1, 0
        g, x1, y1 = egcd(b, a % b)
        return g, y1, x1 - (a // b) * y1

    g, x, y = egcd(240, 46)
    assert g == 2
    assert 240 * x + 46 * y == 2

    # 2. Modular inverse 17 mod 43
    _, inv17, _ = egcd(17, 43)
    inv17 = inv17 % 43
    assert inv17 == 38
    assert (17 * inv17) % 43 == 1

    # 3. Chinese Remainder Theorem: x = 2 mod 3, 3 mod 5, 2 mod 7
    congruences = [(2, 3), (3, 5), (2, 7)]
    M = 3 * 5 * 7  # 105
    x_crt = 0
    for a_i, m_i in congruences:
        M_i = M // m_i
        _, y_i, _ = egcd(M_i, m_i)
        y_i = y_i % m_i
        x_crt = (x_crt + a_i * M_i * y_i) % M

    assert x_crt == 23
    for a_i, m_i in congruences:
        assert x_crt % m_i == a_i

solution_extended_euclid_crt()
```

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Solution 2: Miller-Rabin Primality Testing & Error Analysis
- **Difficulty Tier**: `Level 1`
- **Verification Criterion**: Modular exponentiation sequence verification, detection of non-trivial roots of unity, and refutation of Carmichael numbers.

#### 1. Mathematical Derivation & Proof
Let $n > 2$ be odd with $n - 1 = 2^s \cdot d$ where $d$ is odd.
**Soundness for Primes**:
If $n = p$ is prime, Fermat's Little Theorem states that for all $a \in \{1, \dots, p-1\}$:
$$a^{p-1} = a^{2^s d} \equiv 1 \pmod p$$
In the sequence $x_0 = a^d, x_1 = a^{2d}, \dots, x_s = a^{2^s d} \equiv 1 \pmod p$, each term is the square of the previous term: $x_{r+1} \equiv x_r^2 \pmod p$.
Since $\mathbb{Z}/p\mathbb{Z}$ is a field, the equation $x^2 \equiv 1 \pmod p \iff (x - 1)(x + 1) \equiv 0 \pmod p$ has only two solutions: $x \equiv 1$ or $x \equiv -1 \pmod p$.
Therefore, the first term in the sequence that equals 1 must either be $x_0 = a^d \equiv 1 \pmod p$, or the preceding term must be $-1 \pmod p$ (i.e. $a^{2^r d} \equiv -1 \pmod p$ for some $0 \le r < s$).
If neither condition holds, $n$ CANNOT be prime.

**Rabin's Theorem (1980)**:
If $n$ is composite, the set of non-witnesses $B = \{a \in (\mathbb{Z}/n\mathbb{Z})^* : a \text{ passes Miller-Rabin}\}$ is a proper subgroup of a proper subgroup of $(\mathbb{Z}/n\mathbb{Z})^*$.
Specifically, $|B| \le \frac{1}{4} \phi(n) < \frac{1}{4} n$.
Therefore, testing $k$ independent random bases $a \sim (\mathbb{Z}/n\mathbb{Z})^*$ bounds the probability of falsely declaring a composite number prime by:
$$P(\text{False Positive}) \le \left(\frac{1}{4}\right)^k$$
For $k = 40$, the error probability is $< 2^{-80} \approx 10^{-24}$.

**Carmichael Number Analysis ($n = 561 = 3 \cdot 11 \cdot 17$)**:
For any $a$ coprime to 561, $a^{560} \equiv 1 \pmod{561}$ (Fermat test always fails to detect 561).
However, for Miller-Rabin: $560 = 2^4 \cdot 35$ ($s = 4, d = 35$).
Take $a = 2$:
- $2^{35} \equiv 263 \not\equiv \pm 1 \pmod{561}$
- $263^2 \equiv 166 \not\equiv -1 \pmod{561}$
- $166^2 \equiv 67 \not\equiv -1 \pmod{561}$
- $67^2 \equiv 1 \pmod{561}$.
Notice that $67^2 \equiv 1 \pmod{561}$, but $67 \not\equiv \pm 1 \pmod{561}$.
Thus 67 is a **non-trivial square root of 1 modulo 561**, proving beyond doubt that 561 is composite.

#### 2. Complexity Analysis
- **Time Complexity**: Each test requires $O(\log n)$ modular squarings via binary exponentiation: $O(k \log^3 n)$ bit operations.
- **Space Complexity**: $\Theta(\log n)$ bits of memory.

#### 3. Verification & Trace Implementation
```python
def solution_miller_rabin():
    def is_prime_mr(n, bases=(2, 3, 5, 7, 11)):
        if n < 2:
            return False
        if n in (2, 3):
            return True
        if n % 2 == 0:
            return False

        # Factor n - 1 = 2^s * d
        s = 0
        d = n - 1
        while d % 2 == 0:
            s += 1
            d //= 2

        for a in bases:
            if a >= n:
                continue
            x = pow(a, d, n)
            if x == 1 or x == n - 1:
                continue
            witness = True
            for _ in range(s - 1):
                x = pow(x, 2, n)
                if x == n - 1:
                    witness = False
                    break
            if witness:
                return False  # Definitely composite
        return True

    # Test small primes
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 101, 1009]:
        assert is_prime_mr(p), f"Prime {p} was falsely rejected"

    # Test Carmichael number 561: MUST be detected as composite!
    assert not is_prime_mr(561), "Carmichael number 561 must be detected as composite"
    assert not is_prime_mr(1105), "Carmichael number 1105 must be detected as composite"

solution_miller_rabin()
```

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Solution 3: Lenstra-Lenstra-Lovász (LLL) Lattice Basis Reduction
- **Difficulty Tier**: `Level 2`
- **Verification Criterion**: Exact rational Gram-Schmidt computation, size-reduction invariant $|\mu_{i, j}| \le 1/2$, and Lovász condition satisfaction.

#### 1. Mathematical Derivation & Proof
Let $B = [b_0, \dots, b_{n-1}] \in \mathbb{Q}^{n \times m}$ be a lattice basis.
The Gram-Schmidt orthogonalization $b_i^*$ is defined by:
$$b_i^* = b_i - \sum_{j=0}^{i-1} \mu_{i, j} b_j^* \quad \text{where } \mu_{i, j} = \frac{\langle b_i, b_j^* \rangle}{\|b_j^*\|^2}$$
A basis is $(\delta)$-LLL reduced if:
1. **Size-reduction**: $|\mu_{i, j}| \le \frac{1}{2}$ for all $0 \le j < i < n$.
2. **Lovász Condition**: For all $1 \le k < n$:
   $$\delta \|b_{k-1}^*\|^2 \le \|b_k^* + \mu_{k, k-1} b_{k-1}^*\|^2 = \|b_k^*\|^2 + \mu_{k, k-1}^2 \|b_{k-1}^*\|^2$$
   $$\implies \|b_k^*\|^2 \ge \left(\delta - \mu_{k, k-1}^2\right) \|b_{k-1}^*\|^2 \ge \left(\delta - \frac{1}{4}\right) \|b_{k-1}^*\|^2$$

For $\delta = 3/4$, $\delta - 1/4 = 1/2$. Thus:
$$\|b_k^*\|^2 \ge \frac{1}{2} \|b_{k-1}^*\|^2 \implies \|b_i^*\|^2 \le 2^{j - i} \|b_j^*\|^2$$
Since $b_0 = b_0^*$, for all $j$:
$$\|b_0\|^2 \le 2^j \|b_j^*\|^2$$
Recall that the shortest non-zero vector length satisfies $\lambda_1(\Lambda) \ge \min_{j=0}^{n-1} \|b_j^*\|$.
Therefore:
$$\|b_0\| \le 2^{(n-1)/2} \min_{j} \|b_j^*\| \le 2^{(n-1)/2} \lambda_1(\Lambda)$$
This proves that the first vector of an LLL-reduced basis approximates the shortest non-zero vector within factor $2^{(n-1)/2}$.

**Polynomial Termination (Lenstra, Lenstra, Lovász 1982)**:
Define the potential function $D = \prod_{i=0}^{n-1} d_i$, where $d_i = \prod_{j=0}^i \|b_j^*\|^2 = \det(\Lambda(b_0, \dots, b_i))^2$.
Size-reduction leaves $D$ unchanged. When the Lovász condition is violated and vectors $b_{k-1}$ and $b_k$ are swapped, $d_{k-1}$ decreases by at least a factor of $\delta < 1$, while all other $d_i$ are unchanged. Since $d_i \ge 1$ for integer lattices, $D$ can decrease at most $O(n^2 \log(\max \|b_i\|))$ times. Thus LLL terminates in polynomial time.

#### 2. Complexity Analysis
- **Time Complexity**: $O(n^5 \log^3 B)$ bit operations for an $n$-dimensional lattice with entries bounded by $B$.
- **Space Complexity**: $\Theta(n^2)$ exact rational numbers.

#### 3. Verification & Trace Implementation
```python
def solution_lll_reduction():
    from fractions import Fraction
    from algebra_and_cryptography import LLLBasisReduction

    # Unreduced 3D lattice basis
    basis = [
        [1, 1, 1],
        [-1, 0, 2],
        [3, 5, 6]
    ]

    lll = LLLBasisReduction(basis, delta=Fraction(3, 4))
    assert lll.verify_invariants(), "LLL basis must satisfy size-reduction and Lovasz condition"

    reduced = lll.get_reduced_basis()
    # Verify orthogonality improvement: first vector norm is small
    norm_b0_sq = sum(x**2 for x in reduced[0])
    # The shortest non-zero vector in this lattice has norm^2 = 1 (vector [1, 0, 0] or similar)
    assert norm_b0_sq <= 3, f"LLL failed to find short vector: {reduced[0]}"

solution_lll_reduction()
```

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Solution 4: Babai's Nearest-Plane Algorithm for Closest Vector Problem (CVP)
- **Difficulty Tier**: `Level 3`
- **Verification Criterion**: Successive projection onto LLL orthogonal planes, rounding to integer lattice coordinates, and CVP distance verification.

#### 1. Mathematical Derivation & Proof
Let $B = [b_0, \dots, b_{n-1}]$ be an LLL-reduced basis and $t \in \mathbb{R}^n$ a target vector.
Babai's nearest plane algorithm executes recursively:
1. Initialize $t' = t$.
2. For $k = n-1$ down to $0$:
   - Compute the projection of $t'$ onto $b_k^*$: $c_k = \frac{\langle t', b_k^* \rangle}{\|b_k^*\|^2}$.
   - Round to the nearest integer: $k_k = \lfloor c_k + 1/2 \rceil$.
   - Shift the target: $t' \leftarrow t' - k_k b_k$.
3. Return the lattice point $v = t - t' = \sum_{k=0}^{n-1} k_k b_k$.

**Distance Bound Proof**:
In each coordinate $k$, the residual component along $b_k^*$ is $|c_k - k_k| \le 1/2$.
Because the Gram-Schmidt vectors $b_i^*$ are mutually orthogonal, the distance from target $t$ to returned lattice point $v$ is:
$$\|t - v\|_2^2 = \|t'\|_2^2 = \sum_{k=0}^{n-1} (c_k - k_k)^2 \|b_k^*\|_2^2 \le \frac{1}{4} \sum_{k=0}^{n-1} \|b_k^*\|_2^2$$
Combined with the geometric properties of LLL bases, Babai's nearest plane algorithm achieves an approximation factor of:
$$\|t - v\| \le 2^{n/2} \text{dist}(t, \Lambda)$$
to the exact closest lattice vector.

#### 2. Complexity Analysis
- **Time Complexity**: $\Theta(n^2)$ rational operations once the LLL basis is computed.
- **Space Complexity**: $\Theta(n)$ space for target vectors.

#### 3. Verification & Trace Implementation
```python
def solution_babai_cvp():
    from fractions import Fraction
    from algebra_and_cryptography import babai_cvp_nearest_plane, dot_product

    # LLL-reduced basis in R^3
    basis = [
        [Fraction(1), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(1)]
    ]
    # Target close to [2, 3, -1]
    target = [Fraction(21, 10), Fraction(29, 10), Fraction(-8, 10)]

    closest = babai_cvp_nearest_plane(basis, target)
    expected = [Fraction(2), Fraction(3), Fraction(-1)]
    assert closest == expected, f"Babai CVP failed: expected {expected}, got {closest}"

    # Distance is bounded by sqrt(3)/2 approx 0.866
    diff = [t - c for t, c in zip(target, closest)]
    dist_sq = dot_product(diff, diff)
    assert dist_sq <= Fraction(3, 4)

solution_babai_cvp()
```

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Solution 5: Learning With Errors (LWE) Public Key Encryption & Correctness
- **Difficulty Tier**: `Level 4`
- **Verification Criterion**: Noise accumulation bound $|e_{\text{total}}| < q/4$, encryption/decryption fidelity, and average-case hardness reduction from GapSVP.

#### 1. Mathematical Derivation & Proof
In Regev's (2005) LWE public-key encryption scheme:
- Parameters: modulus $q$, lattice dimension $n$, number of samples $m \approx (1 + \epsilon) n \log q$.
- Secret key: $s \leftarrow \mathbb{Z}_q^n$.
- Public key: $(A, b) \in \mathbb{Z}_q^{m \times n} \times \mathbb{Z}_q^m$ where $A \leftarrow \mathbb{Z}_q^{m \times n}$ and $b = A s + e \pmod q$ with $|e_i| \le B$.

**Encryption of bit $m \in \{0, 1\}$**:
The sender chooses random subset $r \in \{0, 1\}^m$:
$$u = A^T r \pmod q \in \mathbb{Z}_q^n$$
$$v = b^T r + m \left\lfloor \frac{q}{2} \right\rfloor \pmod q \in \mathbb{Z}_q$$

**Decryption Correctness Proof**:
The receiver computes:
$$v - s^T u \pmod q = (b^T r + m \lfloor q/2 \rfloor) - s^T (A^T r)$$
$$= ((A s + e)^T r + m \lfloor q/2 \rfloor) - (r^T A s) = r^T A s + e^T r + m \lfloor q/2 \rfloor - r^T A s$$
$$= m \left\lfloor \frac{q}{2} \right\rfloor + e^T r \pmod q$$
The accumulated error term is the integer dot product:
$$e_{\text{total}} = e^T r = \sum_{i=1}^m e_i r_i$$
Since $|e_i| \le B$ and $r_i \in \{0, 1\}$:
$$|e_{\text{total}}| \le m \cdot B$$
To guarantee error-free decryption, we require $|e_{\text{total}}| < \frac{q}{4}$.
- If $m = 0$: $v - s^T u = e_{\text{total}} \in (-q/4, q/4)$. The distance to $0$ is $< q/4$, while distance to $q/2$ is $> q/4$. The receiver correctly rounds to $0$.
- If $m = 1$: $v - s^T u = \lfloor q/2 \rfloor + e_{\text{total}} \in (q/4, 3q/4)$. The distance to $q/2$ is $< q/4$, while distance to $0$ is $> q/4$. The receiver correctly rounds to $1$.

**Worst-Case to Average-Case Quantum Reduction (Regev 2005)**:
If there exists an efficient polynomial-time algorithm solving Decision-LWE$_{n, q, \chi}$ on average, then there exists a quantum polynomial-time algorithm solving the Shortest Independent Vector Problem ($\text{SIVP}_\gamma$) and the Decisional Shortest Vector Problem ($\text{GapSVP}_\gamma$) in the worst case for all lattices of dimension $n$, with approximation factor $\gamma = \tilde{O}(n / \alpha)$ where $\alpha = B/q$.

#### 2. Complexity Analysis
- **Time Complexity**: Encryption requires matrix-vector product $O(m \cdot n)$ modular additions. Decryption requires inner product $O(n)$ operations.
- **Space Complexity**: $\Theta(m \cdot n \log q)$ bits for public key.

#### 3. Verification & Trace Implementation
```python
def solution_lwe_encryption():
    from algebra_and_cryptography import LearningWithErrorsToy
    import random

    random.seed(101)
    # LWE parameters: n=8, m=16, q=101, error_bound B=1
    # Max error m * B = 16 < q / 4 = 25.25 -> guarantees 100% correctness!
    lwe = LearningWithErrorsToy(n=8, m=16, q=101, error_bound=1)

    message_bits = [1, 0, 1, 1, 0, 0, 1, 0]
    for bit in message_bits:
        ciphertext = lwe.encrypt_bit(bit)
        decrypted = lwe.decrypt_bit(ciphertext)
        assert decrypted == bit, f"LWE decryption error on bit {bit}"

solution_lwe_encryption()
```

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Solution 6: Fully Homomorphic Encryption (FHE): BGV Noise Growth & Modulus Switching
- **Difficulty Tier**: `Level 5`
- **Verification Criterion**: Homomorphic product noise growth $O(B^2)$, modulus switching scaling $p/q$, and noise bound reduction.

#### 1. Mathematical Derivation & Proof
In the Brakerski-Gentry-Vaikuntanathan (BGV 2012) leveled FHE scheme:
Ciphertext $c = (c_0, c_1) \in \mathbb{Z}_q^2$ satisfies:
$$c_0 + c_1 s = m + 2 e \pmod q$$
where $m \in \{0, 1\}$ is the plaintext bit and $|e| \le B \ll q$.

**Homomorphic Multiplication**:
Given two ciphertexts $c^{(1)}, c^{(2)}$ encrypting $m_1, m_2$:
$$(c_0^{(1)} + c_1^{(1)} s)(c_0^{(2)} + c_1^{(2)} s) = (m_1 + 2 e_1)(m_2 + 2 e_2) \pmod q$$
$$= m_1 m_2 + 2 (m_1 e_2 + m_2 e_1 + 2 e_1 e_2) \pmod q$$
The new noise is $e_{\text{mult}} = m_1 e_2 + m_2 e_1 + 2 e_1 e_2$.
If $|e_1|, |e_2| \le B$, then $|e_{\text{mult}}| \le 2 B + 2 B^2 = O(B^2)$ (quadratic noise growth).

**Modulus Switching Transformation**:
Let $p < q$ with $p \equiv q \pmod 2$.
Define the scaled ciphertext $c' = \text{round}\left( \frac{p}{q} c \right)$ with parity preservation $c' \equiv c \pmod 2$:
$$c' = \frac{p}{q} c + \delta \quad \text{where } \|\delta\|_\infty \le 1$$
Evaluate the decryption equation modulo $p$:
$$c_0' + c_1' s = \frac{p}{q} (c_0 + c_1 s) + (\delta_0 + \delta_1 s) = \frac{p}{q} (m + 2 e + k q) + (\delta_0 + \delta_1 s)$$
$$= k p + \frac{p}{q} m + 2 \frac{p}{q} e + (\delta_0 + \delta_1 s) \equiv m + 2 e' \pmod p$$
where the new noise is:
$$e' = \frac{p}{q} e + \frac{1}{2} \left( \frac{p}{q} - 1 \right) m + \frac{1}{2} (\delta_0 + \delta_1 s)$$
Bound on new noise:
$$|e'| \le \frac{p}{q} |e| + O(\|s\|_\infty)$$
Notice that the primary noise term is scaled down by the factor $\frac{p}{q} < 1$.
By choosing a chain of moduli $q_L > q_{L-1} > \dots > q_0$ such that $q_{l-1} / q_l \approx 1/B$, each level of homomorphic multiplication reduces noise back to $O(B)$, enabling evaluation of arithmetic circuits of depth $L$ without expensive bootstrapping.

#### 2. Complexity Analysis
- **Time Complexity**: Modulus switching requires $O(n)$ scalar multiplications and divisions.
- **Space Complexity**: $\Theta(n)$ space per ciphertext.

#### 3. Verification & Trace Implementation
```python
def solution_fhe_modulus_switching():
    # Toy simulation of BGV noise growth and modulus switching
    q = 10007  # Large modulus
    p = 1009   # Smaller modulus (p < q, p == q mod 2)
    s = 3      # Secret key
    m = 1      # Plaintext bit
    e = 50     # Large noise term (B = 50)

    # c0 + c1 * s = m + 2 * e mod q
    # Let c1 = 120, solve for c0
    c1 = 120
    target_val = m + 2 * e
    c0 = (target_val - c1 * s) % q

    # Check decryption at level q
    dec_val_q = (c0 + c1 * s) % q
    noise_q = (dec_val_q - m) // 2
    assert noise_q == e

    # Modulus switching to p: c' = round((p/q) * c)
    c0_prime = round((p / q) * c0)
    c1_prime = round((p / q) * c1)
    # Ensure parity matches for correct mod 2 decoding
    if (c0_prime % 2) != (c0 % 2):
        c0_prime += 1
    if (c1_prime % 2) != (c1 % 2):
        c1_prime += 1

    dec_val_p = (c0_prime + c1_prime * s) % p
    # Scaled noise is reduced by approx factor p/q = 1009/10007 approx 0.1
    # Original noise was 50; new noise should be approx 5
    assert dec_val_p % 2 == m, "Plaintext bit preserved after modulus switching"
    noise_p = (dec_val_p - m) // 2 if dec_val_p >= m else ((dec_val_p + p) - m) // 2
    assert abs(noise_p) < e, f"Modulus switching failed to reduce noise: {noise_p} >= {e}"

solution_fhe_modulus_switching()
```

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Solution 7: Quantum Hardness of Ideal Lattice Problems vs General Lattices
- **Difficulty Tier**: `Level 6`
- **Verification Criterion**: Polynomial quotient ring arithmetic $\mathbb{Z}_q[x]/\langle x^4 + 1 \rangle$, canonical embedding norm bounds, and Biasse-Song quantum algorithm analysis.

#### 1. Mathematical Derivation & Proof
**Ideal Lattices and Ring-LWE**:
Let $\mathcal{R} = \mathbb{Z}[x]/\langle x^n + 1 \rangle$ where $n$ is a power of 2 (the $2n$-th cyclotomic polynomial ring).
An ideal $I \subseteq \mathcal{R}$ corresponds to a full-rank lattice in $\mathbb{Z}^n$ under the coefficient embedding:
$$a(x) = \sum_{i=0}^{n-1} a_i x^i \longleftrightarrow (a_0, a_1, \dots, a_{n-1})^T \in \mathbb{Z}^n$$
Multiplication by $x$ in $\mathcal{R}$ corresponds to the negacyclic shift operator on vectors:
$$x \cdot (a_0 + a_1 x + \dots + a_{n-1} x^{n-1}) = -a_{n-1} + a_0 x + a_1 x^2 + \dots + a_{n-2} x^{n-1}$$
This confers massive algebraic structure: the lattice is invariant under negacyclic permutations.

**The Biasse-Song Quantum Breakthrough (2016)**:
For a *Principal* Ideal Lattice $I = \langle g \rangle \subset \mathcal{R}$, Biasse and Song showed that the Shortest Vector Problem can be solved with sub-exponential approximation factor $2^{\tilde{O}(\sqrt{n})}$ in quantum polynomial time!
*Mechanism*:
1. By taking logarithms of embeddings $\text{Log}(g) = (\ln |\sigma_1(g)|, \dots, \ln |\sigma_n(g)|)$, elements of the unit group $\mathcal{O}_K^\times$ map to the Dirichlet Unit Lattice $\Lambda_U \subset \mathbb{R}^{n-1}$.
2. Using a quantum algorithm for the Continuous Hidden Subgroup Problem (HSP) on $\mathbb{R}^n$, the quantum computer finds the generator of the principal ideal $\langle g \rangle$.
3. Once the generator $g$ is known, close approximations to the shortest vector in $I$ can be found via Babai's algorithm.

**Why Ring-LWE Remains Secure**:
1. Ring-LWE instances do not ask to find a short generator of a principal ideal. Instead, they provide noisy linear samples $(a, b = a \cdot s + e)$ over $\mathcal{R}_q = \mathbb{Z}_q[x]/\langle x^n + 1 \rangle$.
2. The search-to-decision reduction for Ring-LWE (Lyubashevsky, Peikert, Regev 2010) reduces from the general Ideal-SVP problem on arbitrary (non-principal) ideals, for which no sub-exponential quantum algorithm is known.
3. Thus, despite algebraic attacks on specific structured lattices, Ring-LWE and Module-LWE (e.g. CRYSTALS-Kyber, CRYSTALS-Dilithium) maintain robust post-quantum hardness.

#### 2. Complexity Analysis
- **Time Complexity**: Multiplying two polynomials in $\mathbb{Z}_q[x]/\langle x^n + 1 \rangle$ takes $O(n \log n)$ operations using the Number Theoretic Transform (NTT).
- **Space Complexity**: $\Theta(n \log q)$ bits of memory.

#### 3. Verification & Trace Implementation
```python
def solution_ring_lwe_algebra():
    # Polynomial quotient ring R_q = Z_q[x] / (x^4 + 1)
    q = 97
    n = 4

    def poly_mul_negacyclic(a, b):
        # Multiply two polynomials a, b modulo (x^4 + 1) in Z_q
        prod = [0] * (2 * n)
        for i in range(n):
            for j in range(n):
                prod[i + j] = (prod[i + j] + a[i] * b[j]) % q
        # Reduce modulo x^4 = -1
        res = [0] * n
        for k in range(n):
            res[k] = (prod[k] - prod[k + n]) % q
        return res

    # Test polynomial multiplication:
    # a(x) = 1 + 2x, b(x) = 3 + 4x^3
    # Standard product: (1 + 2x)(3 + 4x^3) = 3 + 6x + 4x^3 + 8x^4
    # Since x^4 = -1: 3 + 6x + 4x^3 + 8(-1) = -5 + 6x + 4x^3 = 92 + 6x + 0x^2 + 4x^3 mod 97
    a = [1, 2, 0, 0]
    b = [3, 0, 0, 4]
    c = poly_mul_negacyclic(a, b)

    assert c == [92, 6, 0, 4], f"Negacyclic polynomial multiplication failed: {c}"

    # Verify that x^4 = -1 mod (x^4 + 1):
    # x = [0, 1, 0, 0]
    x_poly = [0, 1, 0, 0]
    x2 = poly_mul_negacyclic(x_poly, x_poly)
    x4 = poly_mul_negacyclic(x2, x2)
    assert x4 == [q - 1, 0, 0, 0], f"x^4 must equal -1 mod 97, got {x4}"

solution_ring_lwe_algebra()
```
