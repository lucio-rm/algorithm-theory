# Sub-Branch 06.2: Abstract Interpretation and Model Checking

**Parent Branch**: [`../`](../README.md) (Formal Verification and Program Logics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Rice's Theorem proves that any non-trivial semantic property of program behavior is undecidable. Static analysis navigates this barrier through two mathematical approaches:
1. **Abstract Interpretation**: Approximate program semantics over an abstract mathematical domain to guarantee sound overapproximation (zero false negatives).
2. **Model Checking**: Systematically explore finite-state or symbolic state spaces to verify temporal logic specifications (LTL, CTL).

---

## 2. Mathematical Formalization

### 2.1 Abstract Domains & Widening
- **Interval Domain**: Maps each variable to an interval $[l, u] \in (\mathbb{R} \cup \{-\infty, +\infty\})^2$. Order: $[l_1, u_1] \sqsubseteq [l_2, u_2] \iff l_2 \le l_1 \text{ and } u_1 \le u_2$.
- **Widening Operator ($\nabla$)**: Guarantees finite convergence for infinite-height lattices (e.g. $[a, b] \nabla [c, d]$ replaces an upper bound with $+\infty$ if $d > b$).
- **Narrowing Operator ($\Delta$)**: Refines the conservative overapproximation after widening stabilization.

### 2.2 Model Checking & IC3/PDR
- **Linear Temporal Logic (LTL)**: Specifies properties along infinite execution traces ($\square P$ globally, $\lozenge P$ eventually, $\bigcirc P$ next, $P \mathcal{U} Q$ until).
- **Automata-Theoretic LTL Checking**: Convert negation of property $\neg \phi$ into a Büchi automaton $\mathcal{B}_{\neg \phi}$; check if language of intersection $\mathcal{M} \times \mathcal{B}_{\neg \phi}$ is empty via cycle detection.
- **Property Directed Reachability (IC3/PDR)**: Avoids unrolling state transitions; incrementally discovers and pushes inductive clauses between time frames to establish an inductive safety invariant.

---

## 3. Enterprise Applications

- **Hardware Microprocessor Verification (Intel / AMD)**: Formal model checking of cache coherence protocols (MESI, MOESI) and instruction decoding pipelines.
- **Automotive ISO 26262 ASIL-D Compliance**: Polyspace and Astrée static analyzers certifying automotive ECU firmware.
