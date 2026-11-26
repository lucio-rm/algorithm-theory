# Branch 07: Algebra, Number Theory & Cryptography

**Disciplinary Code**: `03.07`  
**Parent Stage**: Stage 03 (Beyond Theory of Algorithms & The Multiverse)  
**Divergence Origin**: Core TDA Topic `01.01` (Divide & Conquer: Euclid, Strassen) and `01.07` (Reductions)  
**Companion Implementation**: [`algebra_and_cryptography.py`](algebra_and_cryptography.py)

---

## 1. Plain-Language Overview & Epistemological Motivation

Number theory and abstract algebra have evolved from pure mathematics into the computational engine securing modern digital civilization. While classical algorithms treat integers as raw bitstrings, algebraic complexity exploits hidden group structures, finite fields, polynomial rings, and geometric lattices in $\mathbb{R}^n$ to design fast algorithms and unforgeable cryptographic schemes.

Key pillars of this branch:
1. **Algorithmic Number Theory**: Deterministic polynomial-time primality testing (AKS), randomized primality (Miller-Rabin), sub-exponential integer factoring (Quadratic Sieve, GNFS), and Babai's quasi-polynomial graph isomorphism algorithm.
2. **Lattice-Based Post-Quantum Cryptography**: The geometry of point lattices in $\mathbb{R}^n$, Shortest Vector Problem (SVP), Closest Vector Problem (CVP), the Lenstra-Lenstra-Lovász (LLL) basis reduction algorithm, and Babai's Nearest Plane algorithm.
3. **Worst-Case to Average-Case Reductions**: Regev's Learning With Errors (LWE) and Ring-LWE proving that breaking average-case cryptographic instances is as hard as solving worst-case lattice problems on quantum and classical machines.
4. **Advanced Cryptographic Primitives**: Fully Homomorphic Encryption (FHE, Gentry 2009), polynomial identity testing (PIT, Schwartz-Zippel), and Valiant's algebraic complexity classes ($\mathbf{VP}$ vs $\mathbf{VNP}$).

---

## 2. Mathematical Foundations, Formal Definitions & Landmark Theorems

### 2.1 The Lenstra-Lenstra-Lovász (LLL) Algorithm (1982)
Let $B = [b_1, \dots, b_n] \in \mathbb{R}^{d \times n}$ be linearly independent basis vectors of a lattice $\Lambda = \mathcal{L}(B)$.
Let $B^* = [b_1^*, \dots, b_n^*]$ be the Gram-Schmidt orthogonalization:
$$b_i^* = b_i - \sum_{j=1}^{i-1} \mu_{ij} b_j^*, \quad \text{where } \mu_{ij} = \frac{\langle b_i, b_j^* \rangle}{\|b_j^*\|^2}$$

**Definition 2.1 (LLL-Reduced Basis).** A basis is LLL-reduced with parameter $\delta \in (1/4, 1]$ if:
1. **Size-Reduced**: $|\mu_{ij}| \le 1/2$ for all $1 \le j < i \le n$.
2. **Lovász Condition**: For all $i \in \{2, \dots, n\}$,
   $$\delta \|b_{i-1}^*\|^2 \le \|b_i^*\|^2 + \mu_{i, i-1}^2 \|b_{i-1}^*\|^2$$

**Theorem 2.1 (LLL Guarantees).** For $\delta = 3/4$, the LLL algorithm terminates in $O(n^4 \log B)$ arithmetic operations on $O(n \log B)$-bit integers. The first basis vector satisfies:
$$\|b_1\| \le 2^{(n-1)/4} (\det \Lambda)^{1/n} \quad \text{and} \quad \|b_1\| \le 2^{(n-1)/2} \lambda_1(\Lambda)$$
providing a polynomial-time $2^{(n-1)/2}$-approximation to the Shortest Vector Problem (SVP).

### 2.2 Regev's Learning With Errors (LWE, 2005)
Given dimension $n$, modulus $q$, and error distribution $\chi = \lfloor \mathcal{N}(0, \sigma^2) \rceil \pmod q$:
- Choose secret $s \in \mathbb{Z}_q^n$.
- An LWE sample is a pair $(a, b) \in \mathbb{Z}_q^n \times \mathbb{Z}_q$, where $a \sim \mathcal{U}(\mathbb{Z}_q^n)$ and $b = \langle a, s \rangle + e \pmod q$ with $e \sim \chi$.
- **Decision LWE**: Distinguish $(a, b)$ samples from uniform random pairs $(a, u) \in \mathbb{Z}_q^n \times \mathbb{Z}_q$.

**Theorem 2.2 (Regev 2005).** If there exists an efficient polynomial-time algorithm solving LWE, then there exists a quantum polynomial-time algorithm approximating worst-case Shortest Independent Vectors ($\text{SIVP}$) and $\text{GapSVP}$ to within $\tilde{O}(n/\alpha)$ in any $n$-dimensional lattice.

### 2.3 Valiant's Algebraic Complexity: Permanent vs. Determinant
**Theorem 2.3 (Valiant 1979).** The determinant of an $n \times n$ matrix is in $\mathbf{VP}$ (computable by polynomial-size arithmetic circuits), whereas the permanent of an $n \times n$ matrix is $\mathbf{VNP}$-complete. Proving $\mathbf{VP} \ne \mathbf{VNP}$ is the algebraic analogue of $\mathbf{P} \ne \mathbf{NP}$.

---

## 3. Sub-Branches and Specialized Leaf Topics

1. [`01-algorithmic-number-theory-and-algebra/`](01-algorithmic-number-theory-and-algebra/)
   - Extended Euclidean algorithm, Bézout's identity, Chinese Remainder Theorem.
   - Miller-Rabin randomized primality; Agrawal-Kayal-Saxena (AKS) deterministic primality in $\tilde{O}(\log^6 n)$.
   - Pollard's $\rho$, Quadratic Sieve, and GNFS sub-exponential factoring heuristics.
   - Babai's quasi-polynomial time Graph Isomorphism algorithm ($\exp((\log n)^{O(1)})$).
2. [`02-lattice-based-and-post-quantum-cryptography/`](02-lattice-based-and-post-quantum-cryptography/)
   - Point lattices, Minkowski's first and second theorems, Shortest Vector Problem (SVP).
   - Lenstra-Lenstra-Lovász (LLL) basis reduction algorithm and Gram-Schmidt orthogonalization.
   - Babai's Nearest Plane algorithm for CVP; BKZ reduction; lattice sieving.
   - Regev's LWE, Ring-LWE, Module-LWE, and post-quantum cryptographic primitives.
3. [`03-advanced-cryptographic-primitives/`](03-advanced-cryptographic-primitives/)
   - NIST FIPS 203/204 standards: ML-KEM (Kyber) and ML-DSA (Dilithium).
   - Fully Homomorphic Encryption (FHE): Gentry's bootstrapping, BGV, BFV, CKKS schemes.
   - Arithmetic circuit complexity, Valiant's $\mathbf{VP}$ vs $\mathbf{VNP}$, Schwartz-Zippel PIT.

---

## 4. Multi-Level Progressive Curriculum (Levels 0–5)

- **Level 0 (Intuition)**: Modular arithmetic; why RSA works (Euler's totient); why lattices resist quantum attacks.
- **Level 1 (Basic Number Theory)**: Extended Euclid; fast modular exponentiation; Chinese Remainder Theorem implementation.
- **Level 2 (Lattice Foundations)**: 2D lattice geometry; Gram-Schmidt orthogonalization; fundamental parallelepiped volume.
- **Level 3 (Algorithmic Implementations)**: Exact rational Gram-Schmidt and LLL basis reduction in Python; Babai CVP implementation; toy LWE encryption.
- **Level 4 (Doctoral Advanced Topics)**: Ajtai's worst-case to average-case reduction; Coppersmith's small root finding using LLL; Babai's coherent configurations for Graph Isomorphism.
- **Level 5 (Frontier Doctoral Research)**: Regev's quantum reduction from GapSVP to LWE; Gentry's FHE bootstrapping circuit depth; geometric complexity theory (Mulmuley-Sohoni).

---

## 5. Level 6 Open Research Challenges

- **Challenge 6.1 (Graph Isomorphism in P)**: Can László Babai's quasi-polynomial time algorithm ($\exp((\log n)^{c})$) for Graph Isomorphism be accelerated to polynomial time $n^{O(1)}$?
- **Challenge 6.2 (Valiant's Conjecture $\mathbf{VP} \ne \mathbf{VNP}$)**: Can permanent versus determinant projection lower bounds be proven using geometric complexity theory without encountering representation-theoretic obstructions?

---

## 6. Documented Historical Enterprise Optimization Use Cases

1. **NIST Post-Quantum Standards (FIPS 203 / 204)**:
   - *Problem*: Transitioning global banking and government cryptographic infrastructure away from RSA/ECC before cryptanalytic quantum computers arrive.
   - *Mechanism*: Deployment of ML-KEM (Module-LWE based key encapsulation) and ML-DSA (Module-LWE based digital signatures).
2. **Apple iMessage PQ3 Protocol**:
   - *Problem*: Protecting end-to-end user communication against harvest-now-decrypt-later adversaries.
   - *Mechanism*: Post-quantum ratchet protocol combining traditional elliptic curve keys with periodic Kyber-768 lattice encapsulations.
3. **Zama / Microsoft SEAL (Homomorphic Computation on Encrypted Data)**:
   - *Problem*: Evaluating confidential machine learning inference directly on encrypted customer medical and financial records in untrusted clouds.
   - *Mechanism*: CKKS and TFHE lattice-based homomorphic encryption schemes executing floating-point arithmetic without decryption.

---

## 6.5 Interdisciplinary Boundaries (R3(F))

1. **Why It Belongs**: Diverges from Divide-and-Conquer arithmetic (`01.01`) and Randomized Algorithms (`01.09`) by exploiting rings, finite fields, ideals, and Euclidean lattices both for exact algebraic algorithms (primality, polynomial factorization, Gröbner bases) and for worst-case-to-average-case cryptographic hardness.
2. **What Is Genuinely Algorithmic**: AKS deterministic primality testing, Cantor–Zassenhaus polynomial factorization, Buchberger/$F_4$ Gröbner basis reduction, LLL polynomial-time lattice basis reduction and Babai nearest-plane CVP, Regev's quantum/classical LWE reductions, NTT polynomial multiplication in ML-KEM, and Babai's quasi-polynomial Graph Isomorphism algorithm.
3. **Required Mathematical Foundations**: Modular arithmetic, groups, rings, and finite fields (`00.1`), Gram–Schmidt orthogonalization and Euclidean norms (`00.1`), randomized polynomial identity testing (`01.09`), and complexity reductions (`01.07`).
4. **Topics Belonging to a Separate Discipline**: Pure non-constructive algebraic number theory (class field theory, Langlands program), physical power/EM side-channel hardware shielding, and cryptographic key-management compliance policy lie outside TDA.
5. **Cross-Branch Knowledge Transfer**: Arithmetic circuit complexity ($\mathbf{VP}$ vs. $\mathbf{VNP}$), bilinear tensor rank, and PIT are now housed in the dedicated sibling branch [`03.26 Algebraic Complexity & Tensor Rank`](../26-algebraic-complexity-and-tensor-rank/README.md) (`03.07` focuses on number theory, lattices, and cryptography, while `03.26` develops arithmetic circuits, border rank, and $\omega$); `03.07` also connects to Shor's factoring (`03.04`), SNARKs/STARKs (`03.10`), and lattice monographs ([`lattice-algorithms-and-cryptography.md`](../../other-fields/lattice-algorithms-and-cryptography.md)).
6. **What a Student Should Learn**: Prove LLL basis length bounds and polynomial step count, trace Babai CVP and LWE encryption/decryption error bounds, verify Cantor–Zassenhaus and Buchberger S-polynomials, and run [`algebra_and_cryptography.py`](algebra_and_cryptography.py).

---

## 7. Verified Scientific Bibliography

1. **Lenstra, A. K., Lenstra, H. W., & Lovász, L. (1982)**. *Factoring polynomials with rational coefficients*. **Mathematische Annalen**, 261(4), 515–534. [DOI: 10.1007/BF01457454]
2. **Regev, O. (2009)**. *On lattices, learning with errors, random linear codes, and cryptography*. **Journal of the ACM**, 56(6), 1–40. [DOI: 10.1145/1568318.1568324]
3. **Agrawal, M., Kayal, N., & Saxena, N. (2004)**. *PRIMES is in P*. **Annals of Mathematics**, 160(2), 781–793. [DOI: 10.4007/annals.2004.160.781]
4. **Babai, L. (2016)**. *Graph isomorphism in quasipolynomial time*. **STOC 2016**, 684–697. [DOI: 10.1145/2897518.2897542]
5. **Gentry, C. (2009)**. *Fully homomorphic encryption using ideal lattices*. **STOC 2009**, 169–178. [DOI: 10.1145/1536414.1536440]
6. **Valiant, L. G. (1979)**. *Completeness classes in algebra*. **STOC 1979**, 249–261. [DOI: 10.1145/800135.804419]

---

## 8. Mastery Verification Checklist

- [ ] Can prove LLL basis length bounds ($\|b_1\|_2 \le 2^{(n-1)/4} (\det \Lambda)^{1/n}$) and the $O(n^4 \log B)$ Lovász-swap potential termination proof.
- [ ] Can execute Babai's nearest-plane CVP algorithm and analyze Regev's LWE decryption noise threshold under discrete Gaussian errors.
- [ ] Can trace AKS polynomial congruence verification, Cantor–Zassenhaus equal-degree factorization, and Buchberger's S-polynomial criterion.
- [ ] Can distinguish cryptographic/lattice reductions (`03.07`) from arithmetic circuit lower bounds and bilinear tensor rank ([`03.26`](../26-algebraic-complexity-and-tensor-rank/README.md)).
- [ ] Solved all 7 exercises in [`exercises/problems.md`](exercises/problems.md) against [`exercises/solutions.md`](exercises/solutions.md) and verified [`algebra_and_cryptography.py`](algebra_and_cryptography.py).
