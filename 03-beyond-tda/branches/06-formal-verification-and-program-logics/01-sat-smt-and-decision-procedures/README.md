# Sub-Branch 06.1: SAT, SMT and Decision Procedures

**Parent Branch**: [`../`](../README.md) (Formal Verification and Program Logics)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

Automated decision procedures resolve the satisfiability of mathematical formulas over specific logical theories:
- **SAT**: Propositional boolean formulas in CNF.
- **SMT (Satisfiability Modulo Theories)**: Formulas combining first-order logic with background theories such as uninterpreted functions, real/integer linear arithmetic, bitvectors, and arrays.

---

## 2. Mathematical Formalization

### 2.1 CDCL SAT Architecture
Modern SAT solvers employ:
1. **2-Watched Literals (2WL)**: For each clause, watch only two non-falsified literals. Avoids scanning clauses during backtracking and reduces memory lookups during BCP (Boolean Constraint Propagation).
2. **1-UIP Conflict Analysis**: Cut the implication graph at the First Unique Implication Point to derive an asserting learned clause.
3. **VSIDS Branching Heuristic**: Periodically decay activity scores of variables involved in conflicts.

### 2.2 SMT Architecture: DPLL(T)
In $\text{DPLL}(T)$, a propositional SAT engine handles the boolean skeleton of the formula, while specialized theory solvers validate conjunctions of theory literals:
- **Equality and Uninterpreted Functions (EUF)**: Solved in near-linear time $O(m \alpha(n))$ using Congruence Closure on directed acyclic term graphs.
- **Difference Logic ($x_i - x_j \le c_{ij}$)**: Solved via Bellman-Ford / Floyd-Warshall negative cycle detection on constraint graphs.
- **Linear Real Arithmetic (LRA)**: Solved via Dual Simplex.
- **Nelson-Oppen Combination**: Stably infinite theories exchange equalities over shared variables until either an inconsistency is detected or a joint satisfying model is found.

---

## 3. Enterprise Applications

- **Z3 / CVC5 SMT Solvers**: Core reasoning engines in Microsoft Dafny, Amazon Bedrock automated policy checks, and Ethereum smart contract verification.
