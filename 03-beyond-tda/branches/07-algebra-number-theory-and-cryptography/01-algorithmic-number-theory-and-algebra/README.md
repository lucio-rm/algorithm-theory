# Sub-Branch 07.1: Algorithmic Number Theory and Algebra

**Parent Branch**: [`../`](../README.md) (Algebra, Number Theory & Cryptography)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Algorithmic number theory studies constructive procedures for solving algebraic equations and number-theoretic problems over integers, finite fields, and algebraic number fields. Foundational problems include:
- Finding greatest common divisors and solving modular congruences.
- Deterministic and randomized primality testing.
- Integer factorization and discrete logarithms.
- Graph Isomorphism: determining whether two finite graphs are structurally isomorphic.

---

## 2. Mathematical Formalization

### 2.1 Randomized Primality: Miller-Rabin (1976/1980)
Let $n > 2$ be an odd integer, and write $n - 1 = 2^s \cdot d$ with $d$ odd.
For a random base $a \in \{2, \dots, n-2\}$:
Compute sequence: $a^d \pmod n, a^{2d} \pmod n, \dots, a^{2^s d} \pmod n$.
- If $a^d \not\equiv 1 \pmod n$ and $a^{2^r d} \not\equiv -1 \pmod n$ for all $0 \le r < s$, then $a$ is a **Miller-Rabin witness** to the compositeness of $n$.
- Monier and Rabin proved that for any composite $n$, at least $3/4$ of all bases $a$ are witnesses. Running $k$ independent rounds reduces error probability to $\le 4^{-k}$.

### 2.2 AKS Deterministic Primality (Agrawal, Kayal, Saxena 2002)
Based on the identity: for $n$ prime and $\gcd(a, n) = 1$,
$$(X + a)^n \equiv X^n + a \pmod n$$
AKS evaluates this congruence in the polynomial quotient ring $(\mathbb{Z}/n\mathbb{Z})[X] / (X^r - 1)$ for a small prime $r \approx O(\log^5 n)$ across $O(\sqrt{r} \log n)$ values of $a$.
- Runs in unconditional deterministic polynomial time $\tilde{O}(\log^6 n)$.

### 2.3 Babai's Graph Isomorphism Breakthrough (STOC 2016)
László Babai proved that Graph Isomorphism can be solved in quasi-polynomial time:
$$\exp\left( (\log n)^{O(1)} \right) = \exp(O((\log n)^c))$$
The algorithm decomposes the automorphism group through coherent configurations, Johnson schemes, and recursive split trees, breaking the classical $O(2^{\sqrt{n \log n}})$ barrier.

---

## 3. Enterprise Applications

- **Cryptographic Key Generation (OpenSSL / BoringSSL)**: Fast generation and validation of prime moduli for public-key cryptography using Miller-Rabin and Baillie-PSW primality tests.
- **Chemical Informatics & Molecule Identification**: Using Graph Isomorphism algorithms to detect identical molecular isomers and patent disclosures in chemical drug databases.
