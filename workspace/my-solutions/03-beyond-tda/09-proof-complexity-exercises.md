# Student Exercise Workspace: Proof Complexity & Interactive Proofs

**Branch**: Multiverse Branch 09 (`LOG`)  
**Primary Monograph**: [`09-proof-complexity-and-interactive-proofs.md`](../../../03-beyond-tda/branches/09-proof-complexity-and-interactive-proofs.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 07 (Polynomial-Time Reductions & NP-Completeness)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your formal deduction steps, verifier-prover protocols, and proof-complexity invariants. Once completed, verify your derivations against the authoritative reference solutions in Section 7 of [`09-proof-complexity-and-interactive-proofs.md`](../../../03-beyond-tda/branches/09-proof-complexity-and-interactive-proofs.md).

---

## Exercise 1 (Level 0 — Warmup: Resolution Refutation and DAG Derivation)
*Topic: Propositional Proof Systems & Resolution DAGs*

### Problem Statement
Consider the set of 7 clauses over 3 boolean variables $\{x, y, z\}$:
$$F = \{ (x \lor y), (\neg x \lor y), (x \lor \neg y), (\neg x \lor \neg y \lor z), (\neg x \lor \neg y \lor \neg z), (x \lor y \lor z), (x \lor y \lor \neg z) \}$$
1. Construct a complete Resolution refutation deriving the empty clause $\square$.
2. Represent the refutation as a directed acyclic graph (DAG) where leaves are initial clauses, internal nodes are resolvents labeled by the pivot variable, and the sink is $\square$. Determine the size and width of your refutation.

### My Derivation & Proof Scratchpad
```markdown
[Write your clause resolution steps and DAG structure here]
```

### Self-Check Rubric
- [ ] Explicitly state pivot variable at each resolution step: $\frac{C_1 \lor x \quad C_2 \lor \neg x}{C_1 \lor C_2}$.
- [ ] Count total clauses derived (proof size).
- [ ] Check maximal clause length (proof width).

---

## Exercise 2 (Level 1 — Foundational: Formulation and Width of the Pigeonhole Principle)
*Topic: The Pigeonhole Principle & Width Lower Bounds*

### Problem Statement
The Pigeonhole Principle $\text{PHP}_n^{n+1}$ asserts that $n+1$ pigeons cannot be placed into $n$ holes such that every hole contains at most one pigeon.
1. Formulate $\text{PHP}_n^{n+1}$ as a CNF formula using variables $p_{i, j}$ ($1 \le i \le n+1, 1 \le j \le n$).
2. Prove that every Resolution refutation of $\text{PHP}_n^{n+1}$ must contain a clause of width at least $\frac{n^2}{8}$.

### My Derivation & Proof Scratchpad
```markdown
[Write your CNF encoding and width lower bound argument here]
```

### Self-Check Rubric
- [ ] Correctly encode pigeon clauses $\bigvee_{j=1}^n p_{i, j}$ and hole-exclusion clauses $(\neg p_{i, j} \lor \neg p_{k, j})$.
- [ ] Apply Ben-Sasson & Wigderson width-size relation: $S(F \vdash \square) = \exp\left(\Omega\left(\frac{(w(F \vdash \square) - w(F))^2}{n}\right)\right)$.

---

## Exercise 3 (Level 2 — Interactive Proofs: Graph Non-Isomorphism Protocol & Soundness)
*Topic: Arthur-Merlin Protocols & Private Coins*

### Problem Statement
Let $G_1 = (V, E_1)$ and $G_2 = (V, E_2)$ be two graphs. Define $\text{GNI} = \{ (G_1, G_2) : G_1 \not\cong G_2 \}$.
1. Formulate the Goldwasser–Micali–Rackoff private-coin interactive protocol for $\text{GNI}$.
2. Formally prove that the protocol achieves perfect completeness ($c = 1$) and soundness error $s \le \frac{1}{2}$.
3. Show how sequential repetition can reduce the soundness error to $\le 2^{-k}$.

### My Derivation & Proof Scratchpad
```markdown
[Write your protocol specification and probabilistic error bounds here]
```

### Self-Check Rubric
- [ ] Verifier chooses random bit $b \in \{1, 2\}$ and random permutation $\pi \in S_n$, sending $H = \pi(G_b)$.
- [ ] Show prover can distinguish isomorphic classes if $G_1 \not\cong G_2$.
- [ ] Show prover has success probability exactly $1/2$ if $G_1 \cong G_2$.

---

## Exercise 4 (Level 3 — Algebraic Verification: Sum-Check Over Finite Fields)
*Topic: The Lund-Fortnow-Karloff-Nisan (LFKN) Sum-Check Protocol*

### Problem Statement
Let $\mathbb{F}_{101}$ be the finite field modulo 101. Consider $P(x_1, x_2, x_3) = 2 x_1 x_2 x_3 + 3 x_1^2 x_2 + 5 x_3 \pmod{101}$.
1. Compute the claim $H = \sum_{b_1 \in \{0, 1\}} \sum_{b_2 \in \{0, 1\}} \sum_{b_3 \in \{0, 1\}} P(b_1, b_2, b_3) \pmod{101}$.
2. Trace Round 1 of the Sum-Check protocol: formulate the univariate polynomial $s_1(x_1)$ and the verifier's check $s_1(0) + s_1(1) \equiv H$.
3. Trace the challenge evaluation for $r_1 = 4$.

### My Derivation & Proof Scratchpad
```markdown
[Write your sum-check calculations and round polynomials here]
```

---

## Exercise 5 (Level 4 — Semialgebraic Proofs: Degree-2 Sum-of-Squares and the Goemans–Williamson SDP)
*Topic: Sum-of-Squares Hierarchy & Semidefinite Programming*

### Problem Statement
1. Formulate the degree-2 Sum-of-Squares (SoS) relaxation for MAX-CUT on graph $G = (V, E)$.
2. Define the pseudo-expectation operator $\tilde{\mathbb{E}}$ and prove equivalence to the Goemans-Williamson SDP relaxation.

### My Derivation & Proof Scratchpad
```markdown
[Write your pseudo-expectation definition and Gram matrix equivalence here]
```

---

## Exercise 6 (Level 5 — Research Frontier: The Dinur Expander Random Walk Gap Amplification Lemma)
*Topic: Combinatorial PCP & Expander Random Walk Amplification*

### Problem Statement
Let $G = (V, E)$ be a $d$-regular expander with $\lambda(G) \le \lambda_0 < 1$. Let $\text{UNSAT}(G) = \epsilon$.
1. State the Expander Random Walk Hitting Theorem.
2. Prove that on the powered graph $G^t$, the fraction of unsatisfied edges satisfies $\text{UNSAT}(G^t) \ge C \sqrt{t} \cdot \epsilon$.

### My Derivation & Proof Scratchpad
```markdown
[Write your expander random walk hitting lemma proof here]
```
