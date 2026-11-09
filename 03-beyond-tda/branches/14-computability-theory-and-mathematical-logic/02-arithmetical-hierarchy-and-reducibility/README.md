# Sub-Branch 14.2: Arithmetical Hierarchy and Reducibility

**Parent Branch**: [`../`](../README.md) (Computability Theory and Mathematical Logic)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Not all undecidable problems are equally hard. Some problems (like the Halting Problem) can be verified by witnessing a finite execution run ($\Sigma_1^0$, computably enumerable), while others (like checking whether a machine halts on *all* inputs) require an infinite number of witnesses ($\Pi_2^0$). The Arithmetical Hierarchy classifies undecidable problems according to quantifier complexity over computable relations.

---

## 2. Mathematical Formalization

### 2.1 The Arithmetical Hierarchy
Let $R(x, y_1, \dots, y_k)$ be a computable (decidable) relation over natural numbers:
- $\Sigma_0^0 = \Pi_0^0 = \Delta_0^0$: Decidable languages.
- $\Sigma_k^0$: Sets of the form $\{x : \exists y_1 \forall y_2 \exists y_3 \dots Q y_k \, R(x, y_1, \dots, y_k)\}$.
- $\Pi_k^0$: Sets of the form $\{x : \forall y_1 \exists y_2 \forall y_3 \dots Q y_k \, R(x, y_1, \dots, y_k)\}$.
- $\Delta_k^0 = \Sigma_k^0 \cap \Pi_k^0$.
- Hierarchy Invariant: $\Sigma_k^0 \subset \Sigma_{k+1}^0$, $\Pi_k^0 \subset \Pi_{k+1}^0$, $\Sigma_k^0 \cup \Pi_k^0 \subset \Delta_{k+1}^0$ (strict inclusions for all $k$).

**Canonical Problems**:
- $H_{\text{TM}} \in \Sigma_1^0$-complete (Halting Problem: $\exists t \text{ s.t. } M \text{ halts in } t \text{ steps}$).
- $E_{\text{TM}} = \{\langle M \rangle : L(M) = \emptyset\} \in \Pi_1^0$-complete.
- $\text{TOTAL} = \{\langle M \rangle : \forall x \exists t \, M(x) \text{ halts in } t \text{ steps}\} \in \Pi_2^0$-complete.
- $\text{FINITE} = \{\langle M \rangle : |L(M)| < \infty\} \in \Sigma_2^0$-complete.
- $\text{COF} = \{\langle M \rangle : |L(M)| \text{ is co-finite}\} \in \Sigma_3^0$-complete.

### 2.2 Turing Reducibility & The Jump Operator
An oracle Turing machine $M^A$ can query an oracle for set $A \subseteq \mathbb{N}$ in a single step.
- Turing Reducibility: $B \le_T A$ means $B$ is decidable by a machine with oracle access to $A$.
- Turing Jump: $A' = \{e : M_e^A(e) \text{ halts}\}$.
- Post's Problem: Are there c.e. sets $A$ such that $\emptyset <_T A <_T \emptyset'$? Solved affirmatively by the Friedberg-Muchnik Theorem using priority injury.

---

## 3. Enterprise Applications

- **Verification Tool Classification**: Distinguishing between safety properties ($\Pi_1^0$, refutable by a finite counterexample trace) versus liveness properties ($\Pi_2^0$, requiring infinite cycle arguments).
