# Sub-Branch 10.1: Propositional Proof Complexity

**Parent Branch**: [`../`](../README.md) (Proof Complexity and Verifiable Computation)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Propositional proof complexity investigates the size of proofs required to certify that a boolean formula is a tautology (or that its negation is unsatisfiable). By establishing the non-existence of polynomial-size proofs across increasingly rich logical systems, researchers approach the core question of whether verification can ever be automated in polynomial time ($\mathbf{NP} \stackrel{?}{=} \mathbf{coNP}$).

---

## 2. Mathematical Formalization

### 2.1 The Resolution Proof System
Resolution operates on clauses via a single inference rule:
$$\frac{A \lor x \quad B \lor \neg x}{A \lor B}$$
A refutation of a CNF formula $F$ is a sequence of clauses ending in the empty clause $\bot$.
- **Haken's Exponential Lower Bound (1985)**: For the Pigeonhole Principle formula $\text{PHP}_n^{n+1}$ (encoding that $n+1$ pigeons cannot fit into $n$ holes without sharing), any Resolution refutation has length $2^{\Omega(n)}$.
- **Ben-Sasson-Wigderson Width-Size Theorem (2001)**: The minimal width $w$ of clauses in a resolution refutation controls the refutation size:
  $$\text{Size}(F \vdash \bot) \ge \exp\left( \Omega\left( \frac{(w(F \vdash \bot) - w(F))^2}{n} \right) \right)$$
  Thus proving a linear width lower bound immediately yields an exponential size lower bound!

### 2.2 Stronger Proof Systems
- **Cutting Planes (CP)**: Replaces boolean clauses with linear inequalities over integer variables. Infers Gomory-Chvátal cuts: $\sum a_i x_i \ge b \implies \sum a_i x_i \ge \lceil b/c \rceil$. Exponential lower bounds established by Pudlák (1997) for Clique-Coloring tautologies.
- **Nullstellensatz & Polynomial Calculus**: Refutations via algebraic ideal membership: $1 \in \langle f_1, \dots, f_m \rangle$ over a field $\mathbb{F}$. Degree lower bounds yield exponential size bounds via binomial coefficient expansions.

---

## 3. Enterprise Applications

- **SAT Solver Optimization**: Explaining why CDCL solvers succeed on industrial benchmarks (which have low resolution width) while failing on random hard formulas (which have high resolution width).
- **Proof Trace Logging (DRAT/LRAT)**: Exporting mechanical proof certificates from solvers for formal verification in Isabelle/HOL.
