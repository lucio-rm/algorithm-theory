# Sub-Branch 06.3: Program Logics and Type Theory

**Parent Branch**: [`../`](../README.md) (Formal Verification and Program Logics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Deductive program verification reasons about code using formal mathematical inference rules. Instead of testing runtime executions, a programmer or theorem prover constructs a machine-checkable deductive proof that a program satisfies its pre- and post-conditions.

---

## 2. Mathematical Formalization

### 2.1 Hoare Logic & Weakest Preconditions
A Hoare triple $\{P\} \, C \, \{Q\}$ asserts that if precondition $P$ holds before executing command $C$, and $C$ terminates, postcondition $Q$ will hold.
- **Assignment Axiom**: $\{Q[e / x]\} \, x := e \, \{Q\}$.
- **Composition Rule**: $\frac{\{P\} \, C_1 \, \{R\} \quad \{R\} \, C_2 \, \{Q\}}{\{P\} \, C_1; C_2 \, \{Q\}}$.
- **While Rule**: $\frac{\{I \land b\} \, C \, \{I\}}{\{I\} \, \text{while } b \text{ do } C \, \{I \land \neg b\}}$, where $I$ is an inductive loop invariant.

Dijkstra's **Weakest Precondition ($\text{wp}(C, Q)$)** computes the weakest condition guaranteeing termination in state $Q$. Verification condition generators (VCGen) reduce correctness proofs to SMT queries.

### 2.2 Separation Logic (Reynolds, O'Hearn)
Separation logic models heaplet memories $h: \text{Loc} \rightharpoonup \text{Val}$:
- Empty heap: $\text{emp} \iff \text{dom}(h) = \emptyset$.
- Points-to: $x \mapsto v \iff \text{dom}(h) = \{x\} \text{ and } h(x) = v$.
- Separating conjunction: $(P * Q)(h) \iff \exists h_1, h_2 \text{ s.t. } h_1 \perp h_2, \; h_1 \cup h_2 = h, \; h_1 \models P, \; h_2 \models Q$.
- **Frame Rule**: Allows local proofs of memory mutations to be framed into any larger, unaffected heap context.

### 2.3 Curry-Howard Isomorphism & Dependent Type Theory
- Types correspond to mathematical propositions.
- Programs (terms) correspond to mathematical proofs.
- Evaluation of terms corresponds to proof normalization.
- In Lean 4 and Coq, dependent types (types parameterized by terms, e.g. $\Pi (x : A), B(x)$ and $\Sigma (x : A), B(x)$) provide the foundation for mechanizing entire branches of modern mathematics and certified compilers.

---

## 3. Enterprise Applications

- **CompCert (AbsInt)**: Formally verified optimizing C compiler guaranteed free of miscompilation bugs.
- **Rust / Creusot / Prusti**: Deductive verification frameworks leveraging Rust's ownership and borrow checker to mechanically prove functional correctness of system software.
