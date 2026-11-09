# Exercises: Proof Complexity and Verifiable Computation (Stage 03 — Branch 10)

Welcome to the exercise suite for **Proof Complexity and Verifiable Computation**. This curriculum covers propositional proof systems (Resolution, Cutting Planes, Frege), interactive proof systems (LFKN Sumcheck, GNI), PCPs, succinct arguments (zk-SNARKs, KZG commitments), and the Cook-Reckhow program.

---

### Exercise 1 (Level 0 - Intuitive Introduction): Propositional Resolution Refutations
Let $\Phi$ be an unsatisfiable propositional CNF formula. A Resolution refutation is a sequence of clauses $C_1, C_2, \dots, C_m$ such that each $C_i$ is either an initial clause of $\Phi$ (an axiom) or is derived from two prior clauses $C_j, C_k$ ($j, k < i$) by the resolution inference rule:
$$A \lor x, \quad B \lor \neg x \quad \vdash \quad A \lor B$$
ending with the empty clause $C_m = \bot$.
1. Formulate the sound resolution rule and prove why truth assignments satisfying both premises must satisfy the resolvent.
2. Consider the 2-CNF formula over three variables $x_1, x_2, x_3$:
   $$\Phi = (x_1 \lor x_2) \land (\neg x_1 \lor x_2) \land (x_1 \lor \neg x_2) \land (\neg x_1 \lor \neg x_2)$$
3. Construct an explicit Resolution refutation DAG deriving $\bot$, verifying each step's validity, clause width, and total proof size.

---

### Exercise 2 (Level 1 - Formal Foundations): Cutting Planes and Chvátal-Gomory Rounding
The Cutting Planes (CP) proof system operates on linear inequalities with integer coefficients over variables $x_i \in \{0, 1\}$, represented as $0 \le x_i \le 1$.
1. Formulate the integer rounding rule (Chvátal-Gomory cut): from $\sum_{i=1}^n a_i x_i \ge b$ with $a_i \in \mathbb{Z}$ and $x \in \mathbb{Z}^n$, deduce:
   $$\sum_{i=1}^n a_i x_i \ge \lceil b \rceil$$
2. Prove that Cutting Planes p-simulates Propositional Resolution: show how every clause $C = \bigvee_{i \in P} x_i \lor \bigvee_{j \in N} \neg x_j$ translates to linear inequality:
   $$\sum_{i \in P} x_i + \sum_{j \in N} (1 - x_j) \ge 1$$
   and demonstrate that the resolution step can be derived using non-negative linear combination followed by integer rounding.

---

### Exercise 3 (Level 2 - Theoretical Analysis): The Ben-Sasson-Wigderson Width-Size Relation
Let $\Phi$ be an unsatisfiable CNF formula over $n$ variables with maximum clause width $w(\Phi)$.
1. Define the refutation width $W(\Phi \vdash \bot)$ as the minimum width of the largest clause in any Resolution refutation of $\Phi$.
2. State and prove the Ben-Sasson-Wigderson (2001) theorem:
   $$S(\Phi \vdash \bot) \ge \exp\left( \frac{(W(\Phi \vdash \bot) - w(\Phi))^2}{8 n} \right)$$
   where $S(\Phi \vdash \bot)$ is the minimum size (number of clauses) of a Resolution refutation.
3. Apply this theorem to the Pigeonhole Principle formula $\mathrm{PHP}_n^{n+1}$. Given that $W(\mathrm{PHP}_n^{n+1} \vdash \bot) = \Omega(n)$, deduce Haken's (1985) breakthrough result that any Resolution refutation of $\mathrm{PHP}_n^{n+1}$ requires $2^{\Omega(n)}$ clauses.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): LFKN Sumcheck Protocol
The Sumcheck Protocol (Lund, Fortnow, Karloff, Nisan 1990; Shamir 1992) allows an untrusted algebraic Prover to prove the hypercube sum:
$$H = \sum_{b_1 \in \{0, 1\}} \dots \sum_{b_n \in \{0, 1\}} g(b_1, \dots, b_n) \pmod p$$
to a randomized polynomial-time Verifier using $n$ rounds of interaction.
1. Formulate the protocol: in round $i$, the prover sends univariate polynomial $s_i(X_i) = \sum_{b_{i+1}, \dots, b_n \in \{0, 1\}} g(r_1, \dots, r_{i-1}, X_i, b_{i+1}, \dots, b_n)$.
2. Verifier checks $s_i(0) + s_i(1) \equiv s_{i-1}(r_{i-1}) \pmod p$, picks random challenge $r_i \in \mathbb{F}_p$, and recurses.
3. Prove by induction on $n$ and the Schwartz-Zippel Lemma that if $H \ne \sum_{b} g(b)$, the Verifier accepts with probability at most:
   $$\Pr[\text{Verifier accepts false claim}] \le \frac{d \cdot n}{p}$$
   where $d = \max_i \deg_i(g)$.
4. Execute the interactive protocol on a 3-variable polynomial and verify that an honest prover is accepted with probability 1.0, while a cheated prover is rejected with overwhelming probability.

---

### Exercise 5 (Level 4 - Practical / Applied): Graph Non-Isomorphism and Zero-Knowledge
Let $G_0 = (V, E_0)$ and $G_1 = (V, E_1)$ be two graphs on $n$ vertices. The language $\mathrm{GNI} = \{(G_0, G_1) : G_0 \not\cong G_1\}$ belongs to $\mathbf{coNP}$.
1. Formulate the Goldwasser-Micali-Rackoff (1985) interactive proof system for GNI:
   - Verifier picks random bit $b \in \{0, 1\}$ and random permutation $\pi \in S_n$, sending $H = \pi(G_b)$ to Prover.
   - Prover determines which graph $G_{b'}$ is isomorphic to $H$ and sends $b'$ back.
   - Verifier accepts if $b' = b$.
2. Prove that if $G_0 \not\cong G_1$, an honest prover succeeds with probability 1.0. If $G_0 \cong G_1$, prove that any prover succeeds with probability at most $1/2$.
3. Over $k$ sequential rounds, show soundness error decays as $2^{-k}$.
4. Implement the protocol and construct a polynomial-time Honest-Verifier Zero-Knowledge (HVZK) simulator that samples transcripts with total variation distance 0 from the real interaction.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): KZG Polynomial Commitments and zk-SNARKs
Let $\mathbb{F}_p$ be a prime field and let $e: G_1 \times G_2 \to G_T$ be an asymmetric pairing over elliptic curve groups. In the Kate-Zaverucha-Goldberg (KZG 2010) commitment scheme:
Structured Reference String (SRS): $(\{ [s^i]_1 \}_{i=0}^d, [1]_2, [s]_2)$ for secret trapdoor $s \in \mathbb{F}_p^*$.
1. Commitment: for polynomial $f(X) = \sum_{i=0}^d c_i X^i$, compute $C = [f(s)]_1 = \sum_{i=0}^d c_i [s^i]_1$.
2. Evaluation Proof: to prove $f(z) = y$, the quotient polynomial $q(X) = \frac{f(X) - y}{X - z}$ is evaluated at $s$: $\pi = [q(s)]_1$.
3. Pairing Verification: prove that the pairing equation:
   $$e(C - [y]_1, [1]_2) = e(\pi, [s]_2 - [z]_2)$$
   holds if and only if $f(z) = y$ under the $d$-Strong Diffie-Hellman ($d$-SDH) hardness assumption.
4. Implement polynomial division over $\mathbb{F}_p$ and verify the KZG quotient identity algebraically.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): The Cook-Reckhow Program and Super-Polynomial Frege Lower Bounds
The Cook-Reckhow (1979) program establishes that $\mathbf{NP} = \mathbf{coNP}$ if and only if there exists a polynomially bounded propositional proof system (super proof system).
1. Define the propositional proof systems hierarchy:
   $$\text{Truth Tables} \prec \text{Resolution} \prec \text{Cutting Planes} \prec \text{Bounded-Depth Frege } \mathrm{AC}^0[p] \prec \text{Frege} \prec \text{Extended Frege (EF)}$$
2. Formulate the Frege and Extended Frege systems, where EF allows the introduction of extension axioms $p \leftrightarrow \phi$ defining new variables.
3. Formulate Krajíček and Pudlák's Feasible Interpolation method and explain why it fails to prove lower bounds for Frege systems under standard cryptographic hardness assumptions (existence of one-way functions).
4. Survey the frontier open problem: proving super-polynomial lower bounds for Frege proofs of random 3-CNF formulas at the satisfiability threshold $\alpha \approx 4.267$, and explain how this connects to non-commutative circuit lower bounds and meta-complexity.
