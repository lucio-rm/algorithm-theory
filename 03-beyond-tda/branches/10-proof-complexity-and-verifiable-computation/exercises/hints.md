# Hints: Proof Complexity and Verifiable Computation (Stage 03 — Branch 10)

---

### Exercise 1: Propositional Resolution Refutations
- **Hint 1 (Structural Insight)**: Any assignment satisfying $(A \lor x)$ and $(B \lor \neg x)$ must satisfy $A$ if $x$ is False, or satisfy $B$ if $x$ is True. In either case, $(A \lor B)$ is True.
- **Hint 2 (Algorithmic Step)**: From $(x_1 \lor x_2)$ and $(\neg x_1 \lor x_2)$, resolve on $x_1$ to derive $(x_2)$. From $(x_1 \lor \neg x_2)$ and $(\neg x_1 \lor \neg x_2)$, resolve on $x_1$ to derive $(\neg x_2)$.
- **Hint 3 (Deriving Contradiction)**: Resolve $(x_2)$ and $(\neg x_2)$ on pivot $x_2$ to obtain the empty clause $\bot = \emptyset$. Total size is 7 steps (4 axioms + 3 inferences).

---

### Exercise 2: Cutting Planes and Chvátal-Gomory Rounding
- **Hint 1 (Structural Insight)**: Clause $(x_1 \lor \neg x_2)$ means $x_1 + (1 - x_2) \ge 1 \iff x_1 - x_2 \ge 0$.
- **Hint 2 (Simulation of Resolution)**: Given $L_1 + x \ge 1$ and $L_2 + (1 - x) \ge 1$, adding them directly yields $L_1 + L_2 + 1 \ge 2$, which simplifies to $L_1 + L_2 \ge 1$. No fractional rounding is even required for pure resolution!
- **Hint 3 (Chvátal-Gomory Power)**: Consider $2x_1 + 2x_2 \ge 1$. Dividing by 2 yields $x_1 + x_2 \ge 1/2$. Applying $\lceil \cdot \rceil$ to the right hand side gives $x_1 + x_2 \ge 1$, which cuts off fractional vertices $(1/2, 0)$ without eliminating any integer solution.

---

### Exercise 3: The Ben-Sasson-Wigderson Width-Size Relation
- **Hint 1 (Structural Insight)**: Ben-Sasson and Wigderson convert a small-size resolution refutation into a small-width refutation using restriction strategies on high-frequency literals.
- **Hint 2 (Pigeonhole Formula)**: For $\mathrm{PHP}_n^{n+1}$, any clause refutation must keep track of at least $n/2$ pigeon-hole assignments simultaneously to prevent consistent extensions, yielding $W(\mathrm{PHP}_n^{n+1} \vdash \bot) \ge n/2$.
- **Hint 3 (Size Lower Bound)**: Substitute $W = \Omega(n)$ and $w(\Phi) = O(1)$ into the BSW inequality: $S \ge \exp(\Omega(n^2 / n)) = \exp(\Omega(n)) = 2^{\Omega(n)}$.

---

### Exercise 4: LFKN Sumcheck Protocol
- **Hint 1 (Structural Insight)**: The univariate polynomial $s_i(X_i)$ sent by the prover in round $i$ has degree at most $d$. Over $\mathbb{F}_p$, specifying $d+1$ evaluations uniquely determines $s_i$.
- **Hint 2 (Schwartz-Zippel Lemma)**: If a cheating prover sends an incorrect polynomial $\tilde{s}_i \ne s_i$, they can agree at $\tilde{s}_i(r_i) = s_i(r_i)$ at most at $d$ roots in $\mathbb{F}_p$.
- **Hint 3 (Soundness Recursion)**: By union bound across $n$ rounds, the probability that the verifier chooses a challenge that masks the lie in any round is at most $\sum_{i=1}^n \frac{d}{p} = \frac{d \cdot n}{p}$.

---

### Exercise 5: Graph Non-Isomorphism and Zero-Knowledge
- **Hint 1 (Structural Insight)**: If $G_0 \not\cong G_1$, the prover can use unbounded computation to check which of $\{G_0, G_1\}$ is isomorphic to $H = \pi(G_b)$. Only one is isomorphic, so Prover answers $b' = b$ with certainty.
- **Hint 2 (Soundness Error)**: If $G_0 \cong G_1$, then $\pi(G_0)$ and $\pi(G_1)$ have identical distribution over the isomorphism class of $G_0$. The message $H$ provides zero information about $b$, so $\Pr[b' = b] = 1/2$.
- **Hint 3 (HVZK Simulation)**: An honest-verifier simulator chooses $b \in \{0, 1\}$ uniformly, picks permutation $\pi \in S_n$, sets $H = \pi(G_b)$, and records transcript $(H, b)$. This simulated distribution is identical to the real protocol transcript.

---

### Exercise 6: KZG Polynomial Commitments and zk-SNARKs
- **Hint 1 (Structural Insight)**: By the factor theorem, $z$ is a root of $f(X) - y \iff (X - z)$ divides $f(X) - y$ in $\mathbb{F}_p[X]$.
- **Hint 2 (Polynomial Division)**: The quotient $q(X) = \frac{f(X) - y}{X - z}$ is computed using synthetic division (Ruffini's rule) in $O(d)$ field operations.
- **Hint 3 (Pairing Property)**: Bilinearity $e(g^a, g^b) = e(g, g)^{ab}$ ensures that:
  $e(C - [y]_1, [1]_2) = e(g_1^{f(s) - y}, g_2) = e(g_1, g_2)^{f(s) - y} = e(g_1^{q(s)}, g_2^{s - z}) = e(\pi, [s]_2 - [z]_2)$.

---

### Exercise 7: The Cook-Reckhow Program and Super-Polynomial Frege Lower Bounds
- **Hint 1 (Structural Insight)**: The Cook-Reckhow theorem shows that a polynomially bounded proof system exists if and only if $\mathrm{TAUT} \in \mathbf{NP}$, which is equivalent to $\mathbf{NP} = \mathbf{coNP}$.
- **Hint 2 (Extended Frege Definition)**: Extended Frege allows declaring new formula abbreviations $p \leftrightarrow \phi$, where $p$ is a fresh propositional variable not appearing in $\phi$ or earlier lines.
- **Hint 3 (Natural Proofs / Feasible Interpolation Barrier)**: Feasible interpolation extracts boolean circuits from proofs of disjoint $\mathbf{NP}$-pairs. Since Frege systems can reason about cryptographic pseudorandom generators, feasible interpolation for Frege would break public-key cryptography (e.g. RSA / Diffie-Hellman), which is why standard techniques stall.
