# Sub-Branch 07.1 — Algorithmic Number Theory and Algebra

> **Parent Branch**: [Algebra, Number Theory and Cryptography](../README.md)  
> **Companion Module**: [`algebra_and_cryptography.py`](../algebra_and_cryptography.py) (`aks_primality_test`, `_poly_mul_mod`, `_poly_pow_mod`, `_euler_phi`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Classical computer science treats integer arithmetic ($+, \times, \bmod$) as constant-time operations, yet for $1024$-bit or $4096$-bit cryptographic integers, the bit-length $b = \log_2 n$ is the true input size. An $O(\sqrt{n})$ trial-division factoring loop takes $O(2^{b/2})$ steps—exponential in the input bits!

**Algorithmic number theory** designs procedures that run in $\operatorname{poly}(\log n)$ bit operations using modular exponentiation, group structure in $(\mathbb{Z}/n\mathbb{Z})^\times$, and polynomial quotient rings. While primality testing admits both ultra-fast randomized witnesses (Miller–Rabin) and unconditional deterministic polynomial-time proofs (AKS), integer factorization and discrete logarithms remain classically sub-exponential ($L_n[1/3]$), grounding RSA and Diffie–Hellman—while Graph Isomorphism sits in quasi-polynomial time $\exp((\log n)^{O(1)})$ via Babai's group-theoretic local-certificates breakthrough.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $n \in \mathbb{Z}_{>1},\, b = \lceil \log_2 n \rceil$ | Target integer and its binary representation length. |
| $(\mathbb{Z}/n\mathbb{Z})^\times$ | Multiplicative group of units $\{a \in \{1,\dots,n-1\} : \gcd(a, n) = 1\}$ of order $\varphi(n)$. |
| $n - 1 = 2^s \cdot d$ | Decomposition of odd $n - 1$ with $s \ge 1$ and odd integer $d \ge 1$. |
| $\mathbf{B}_n \subset (\mathbb{Z}/n\mathbb{Z})^\times$ | Set of bases $a$ passing the Miller–Rabin strong pseudoprime test for $n$. |
| $\mathbb{Z}_n[X]/(X^r - 1)$ | Cyclotomic-style polynomial quotient ring over $\mathbb{Z}/n\mathbb{Z}$ used in AKS. |
| $\operatorname{ord}_r(n)$ | Multiplicative order of $n$ modulo $r$: smallest $k \ge 1$ such that $n^k \equiv 1 \pmod r$. |

- **Primality (`PRIMES`)**: Given integer $n$ in binary ($b$ bits), decide in $\operatorname{poly}(b)$ time whether $n$ is prime or composite.

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Soundness of Miller–Rabin and Failure on Carmichael Numbers
**Theorem 3.1 (Rabin 1980; Monier 1980).** *If $n > 2$ is an odd prime, every base $a \in \{1, \dots, n-1\}$ satisfies either $a^d \equiv 1 \pmod n$ or $a^{2^r d} \equiv -1 \pmod n$ for some $0 \le r < s$. Conversely, if $n$ is odd composite, at most $\frac{1}{4}\varphi(n)$ bases $a \in (\mathbb{Z}/n\mathbb{Z})^\times$ pass this test.*

*Proof of Prime Completeness & Non-Trivial Square Root Property.*
1. If $n$ is prime, Fermat's Little Theorem gives $a^{2^s d} = a^{n-1} \equiv 1 \pmod n$.
2. Because $\mathbb{Z}/n\mathbb{Z}$ is a field when $n$ is prime, the polynomial $X^2 - 1 \equiv (X - 1)(X + 1) \equiv 0 \pmod n$ has **only** the two trivial roots $\pm 1 \pmod n$.
3. Working backward along the squaring sequence $x_0 = a^d, x_1 = a^{2d}, \dots, x_s = a^{2^s d} \equiv 1 \pmod n$: if $x_0 \not\equiv 1 \pmod n$, let $r + 1 \le s$ be the first index with $x_{r+1} \equiv 1 \pmod n$. Since $x_r^2 \equiv 1 \pmod n$ and $x_r \not\equiv 1 \pmod n$, primality forces $x_r \equiv -1 \pmod n$.
4. Conversely, for composite $n$ that is not a prime power ($n = p_1^{e_1} \cdots p_k^{e_k}$ with $k \ge 2$), the Chinese Remainder Theorem implies $\mathbb{Z}/n\mathbb{Z}$ admits non-trivial square roots of $1$; counting solutions in the subgroup $H = \{a \in (\mathbb{Z}/n\mathbb{Z})^\times : a^{2^{t} d} \equiv 1 \pmod n\}$ for the largest $t$ where $-1 \pmod n$ appears shows $|\mathbf{B}_n| \le \frac{1}{4}\varphi(n)$ (with equality on Carmichael numbers like $n = p q r$ when $p \equiv q \equiv r \equiv 3 \pmod 4$? Specifically, for $n = 3 \times 11 \times 17$ or $p q$ products, $|B_n| \le \varphi(n)/4$). $\blacksquare$

### B. Agrawal–Kayal–Saxena (AKS) Polynomial Congruence Criterion (2002)
**Lemma 3.2 (Freshman's Dream Characterization of Primes).** *Let $a \in \mathbb{Z}$ and $n \ge 2$ with $\gcd(a, n) = 1$. Then $n$ is prime if and only if $(X + a)^n \equiv X^n + a \pmod n$ in $\mathbb{Z}[X]$.*

*Proof.* By the Binomial Theorem, $(X + a)^n - (X^n + a) = \sum_{k=1}^{n-1} \binom{n}{k} a^{n-k} X^k$.
- If $n$ is prime, $n \mid \binom{n}{k} = \frac{n!}{k!(n-k)!}$ for every $1 \le k \le n-1$, so every middle coefficient vanishes mod $n$.
- If $n$ is composite with prime divisor $p \mid n$ ($p^e \| n$), the coefficient of $X^p$ is $\binom{n}{p} a^{n-p}$. Because $p$ divides $n$ only to power $e$ and $\binom{n}{p} = \frac{n}{p} \cdot \frac{(n-1)\cdots(n-p+1)}{(p-1)!}$, $p^e \nmid \binom{n}{p}$, and since $\gcd(a, p) = 1$, $n \nmid \binom{n}{p} a^{n-p}$, so the polynomial is non-zero mod $n$. $\blacksquare$

To evaluate this efficiently without degree-$n$ polynomials, AKS chooses a small $r = O(\log^5 n)$ with $\operatorname{ord}_r(n) > \log_2^2 n$, reduces modulo $X^r - 1$, and checks $(X + a)^n \equiv X^n + a \pmod{X^r - 1, n}$ for $1 \le a \le \lfloor \sqrt{\varphi(r)} \log_2 n \rfloor$. Using an algebraic group-size lower bound on the subgroup generated by $(X + a)$ in $\mathbb{F}_p[X]/(h(X))$, if all checks pass and $n$ is not a perfect power, $n$ must be prime!

---

## 4. Worked Numerical Trace

Trace **Miller–Rabin** on the smallest Carmichael number $n = 561 = 3 \times 11 \times 17$:
- Note that $\varphi(561) = 2 \cdot 10 \cdot 16 = 320$, and $\lambda(561) = \operatorname{lcm}(2, 10, 16) = 80 \mid 560$, so $a^{560} \equiv 1 \pmod{561}$ for *every* base $\gcd(a, 561) = 1$—the Fermat primality test fails completely!
- Factor $n - 1 = 560 = 2^4 \cdot 35$, so $s = 4$ and $d = 35$.
- Choose base $a = 2$:
  1. $x_0 = 2^{35} \bmod 561 = 263 \not\equiv \pm 1 \pmod{561}$.
  2. $x_1 = 263^2 \bmod 561 = 69{,}169 \bmod 561 = 166 \not\equiv -1$.
  3. $x_2 = 166^2 \bmod 561 = 27{,}556 \bmod 561 = 67 \not\equiv -1$.
  4. $x_3 = 67^2 \bmod 561 = 4{,}489 \bmod 561 = 1$!
- **Detection & Factor Extraction**: Notice $x_2 = 67 \not\equiv \pm 1 \pmod{561}$ yet $x_2^2 \equiv 1 \pmod{561}$: $67$ is a non-trivial square root of unity modulo $561$! Base $a = 2$ immediately certifies $561$ is composite, and moreover:
  $$\gcd(67 - 1, 561) = \gcd(66, 561) = 33, \qquad \gcd(67 + 1, 561) = \gcd(68, 561) = 17,$$
  splitting $561 = 33 \times 17$ directly!

---

## 5. Complexity Comparison Table

| Problem / Algorithm | Deterministic / Randomized | Bit-Complexity ($b = \log_2 n$) | Current Status |
| :--- | :--- | :--- | :--- |
| **Euclidean GCD** | Deterministic | $O(b^2)$ (or $\tilde{O}(b)$ via Lehmer–Schönhage) | Optimal up to log factors |
| **Miller–Rabin Primality** | Randomized (1-sided error) | $O(k \cdot b^3)$ (or $\tilde{O}(k b^2)$ via FFT) | Standard in cryptography |
| **AKS Primality Test** | Deterministic unconditional | $\tilde{O}(b^6)$ (Lenstra–Pomerance variant) | $\text{PRIMES} \in \mathbf{P}$ |
| **Integer Factoring (GNFS)** | Heuristic sub-exponential | $\exp\!\big((\frac{64}{9} b)^{1/3} (\log b)^{2/3}(1+o(1))\big)$ | Classical bottleneck; Shor $O(b^3)$ |
| **Graph Isomorphism (Babai 2016)** | Deterministic | $\exp(O((\log n)^c))$ quasi-polynomial | Open whether $\in \mathbf{P}$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Fermat Test Trap on Carmichael Numbers**: Checking only $a^{n-1} \equiv 1 \pmod n$ fails with probability $1$ (modulo $\gcd(a, n) > 1$) on infinitely many Carmichael numbers ($561, 1105, 1729, \dots$; Alford–Granville–Pomerance 1994). Always verify the full square-root chain $a^{2^r d} \pmod n$!
2. **Perfect-Power Omission in AKS**: AKS assumes $n$ is not of the form $a^b$ ($b \ge 2$); failing to run the $O(\log^3 n)$ integer-root pre-check breaks soundness on prime powers like $n = 25$ or $n = 121$ when $r$ divides $p - 1$.
3. **Python Implementation Walkthrough ([`algebra_and_cryptography.py`](../algebra_and_cryptography.py))**:
   - `aks_primality_test(n)`: Implements perfect-power check, order-$r$ search, and repeated squaring in $\mathbb{Z}_n[X]/(X^r - 1)$ via `_poly_mul_mod` and `_poly_pow_mod`.
   - `buchberger_groebner_basis`: Exact rational Gröbner basis completion via Buchberger's S-polynomial criterion (`[buchberger2006algorithm]`).
   - `cantor_zassenhaus_edf`: Equal-degree polynomial factorization over odd finite fields $\mathbb{F}_p[X]$ (`[cantor1981new]`).

---

## 7. Polynomial Algebra Extensions: Gröbner Bases & Cantor–Zassenhaus Factorization

### A. Buchberger's S-Polynomial Criterion (`[buchberger2006algorithm]`) & Faugère $F_4$
Given a monomial ordering $\prec$ (such as graded reverse lexicographic `grevlex`) on $k[x_1, \dots, x_m]$, denote each nonzero polynomial's leading monomial $\mathrm{LM}(f)$ and leading term $\mathrm{LT}(f) = \mathrm{LC}(f)\mathrm{LM}(f)$. For any two nonzero $f, g \in k[x_1, \dots, x_m]$, define their **S-polynomial**:
$$S(f, g) = \frac{\gamma}{\mathrm{LT}(f)} f - \frac{\gamma}{\mathrm{LT}(g)} g, \qquad \gamma = \operatorname{lcm}(\mathrm{LM}(f), \mathrm{LM}(g)).$$
- **Buchberger's Criterion (`[buchberger2006algorithm]`; 1965 PhD thesis)**: *A finite generating set $G = \{g_1, \dots, g_t\}$ for an ideal $I = \langle G \rangle$ is a **Gröbner basis** with respect to $\prec$ ($\langle \mathrm{LT}(G) \rangle = \langle \mathrm{LT}(I) \rangle$) **if and only if** the multivariate division remainder $\overline{S(g_i, g_j)}^G = 0$ for every pair $1 \le i < j \le t$.*
  - *Proof Idea*: In any syzygy combination $\sum c_i x^{\alpha_i} g_i$ whose leading terms cancel at total monomial $\delta$, pairwise cancellation expresses the cancellation as a linear combination of scaled S-polynomials $x^{\beta_{ij}} S(g_i, g_j)$ with strictly smaller multidegree when $\overline{S(g_i, g_j)}^G = 0$.
- **Matrix Linearization via Faugère's $F_4$**: Jean-Charles Faugère (1999, *J. Pure Appl. Algebra*, DOI `10.1016/S0022-4049(99)00005-5`) accelerated Buchberger's algorithm by reducing many critical pairs simultaneously via sparse Gaussian elimination over **Macaulay matrices** rather than sequential single-polynomial division.

### B. Cantor–Zassenhaus Equal-Degree Factorization (`[cantor1981new]`)
Given a monic squarefree polynomial $f(X) = \prod_{i=1}^r p_i(X) \in \mathbb{F}_q[X]$ ($q$ odd, $r \ge 2$) where every irreducible factor $p_i$ has degree $d$:
1. By the Chinese Remainder Theorem, $\mathbb{F}_q[X]/(f) \cong \prod_{i=1}^r \mathbb{F}_q[X]/(p_i) \cong (\mathbb{F}_{q^d})^r$.
2. Sampling a uniform polynomial $a(X) \in \mathbb{F}_q[X]/(f)$ maps independently to uniform elements $a_i \in \mathbb{F}_{q^d}$. Since $q^d - 1$ is even, exactly half of $\mathbb{F}_{q^d}^\times$ satisfies $a_i^{(q^d - 1)/2} \equiv +1 \pmod{p_i}$ and half satisfies $-1 \pmod{p_i}$.
3. Therefore $\gcd\!\big(f(X),\; a(X)^{(q^d - 1)/2} - 1\big)$ yields a non-trivial divisor of $f$ with probability $\ge 1 - 2^{-(r-1)} \ge 1/2$ per trial in expected time $\tilde{O}(d^2 \deg f \log q)$. $\blacksquare$

---

## 8. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md) | [`quantum-circuits-and-algorithms`](../../04-quantum-computation-and-information/01-quantum-circuits-and-algorithms/README.md).
- **Verified References**: Agrawal, Kayal & Saxena (2004, *Ann. Math.*); Babai (2016, DOI `10.1145/2897518.2897542`); Shor (1997, DOI `10.1137/S0097539795293172`); Buchberger (`[buchberger2006algorithm]`, DOI `10.1016/j.jsc.2005.09.007`); Faugère (1999, *J. Pure Appl. Algebra*, DOI `10.1016/S0022-4049(99)00005-5`); Cantor & Zassenhaus (`[cantor1981new]`, DOI `10.1090/S0025-5718-1981-0606517-5`).
- **Mastery Check**:
  - [ ] Explain why Carmichael numbers fool the Fermat test yet are detected with probability $\ge 3/4$ by Miller–Rabin.
  - [ ] Prove Lemma 3.2 ($(X+a)^n \equiv X^n + a \pmod n \iff n$ prime) and explain why AKS reduces modulo $X^r - 1$.
  - [ ] Compute Buchberger S-polynomials under `lex`/`grevlex` and explain how Cantor–Zassenhaus splits degree-$d$ factors over $\mathbb{F}_q[X]$.
  - [ ] Trace Miller–Rabin on $n = 561, a = 2$ and extract non-trivial factors using $\gcd(x_r \pm 1, n)$.
  - [ ] State Babai's quasi-polynomial complexity bound for Graph Isomorphism.
