# Practical Project 04: SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic

**Identifier**: `smt-decision-engine`  
**Paradigms**: Stage 03 Branch 12 (Formal Verification / DPLL(T)) + Stage 01 (Simplex Linear Programming & Farkas Lemma) + Stage 00 (Two-Watched-Literals & Graph Adjacency)  
**Standard**: AGENTS.md Rules 3, 10 & integrative-project-design Protocol  
**Language**: Pure Python 3 standard library (zero external dependencies)

---

## 1. Problem Statement & Motivation

Automated formal verification of safety-critical software, aerospace flight controls, and cloud identity access policies (such as **Microsoft Z3 theorem prover**, **Amazon AWS IAM Zelkova policy checker**, and **seL4 microkernel verification**) relies on **Satisfiability Modulo Theories (SMT)**.

While propositional SAT solvers determine the truth value of arbitrary boolean logic, practical engineering formulas involve arithmetic inequalities, pointer offsets, and physical bounds (e.g., $x \le y + 4 \lor \text{velocity} \ge 340$).

This project implements a complete **DPLL(T) SMT solver** for Quantifier-Free Linear Real Arithmetic ($\text{QF\_LRA}$), coupling a Conflict-Driven Clause Learning (CDCL) SAT engine with an exact rational Phase-I Simplex theory solver.

---

## 2. Formal Calculus & DPLL(T) Architecture

The DPLL(T) architecture abstracts theory constraints into boolean proxy literals and iteratively refines the search:

```
                  +---------------------------+
                  |  Input SMT Formula F(x)   |
                  +---------------------------+
                                |
                                v
                +-------------------------------+
                | Boolean Abstraction Purifier  |
                +-------------------------------+
                                |
           +--------------------+--------------------+
           |                                         |
           v                                         |
+----------------------+                             |
|  CDCL SAT Solver     |                             |
|  (2WL + 1-UIP)       |                             |
+----------------------+                             |
           | Propositional Model                     |
           v                                         |
+----------------------+                             |
| Theory Solver T_LRA  |                             |
| (Exact Rational      |<----------------------------+
|  Phase-I Simplex)    |
+----------------------+
      /          \
     /            \
[Feasible]    [Infeasible]
    |               |
    v               v
  SAT &        Generate T-Conflict Clause:
  Model      ~ (c_1 /\ c_2 /\ ... /\ c_k)
             and backjump in CDCL solver.
```

### Simplex Tableau Invariants
- All computations utilize `fractions.Fraction` to eliminate floating-point drift and rounding errors.
- Pivoting strictly adheres to **Bland's smallest-subscript rule**, mathematically precluding cycling and guaranteeing finite termination.
- When Phase-I artificial variable sum $z^* > 0$, the solver extracts a Farkas certificate proving infeasibility of the polyhedral intersection.

---

## 3. Industrial Relevance & Real-World Impact

- **Microsoft Z3 & CVC5**: Backbones of static program analysis (Infer, Boogie, Dafny) and symbolic execution.
- **AWS Automated Reasoning Group**: Evaluates AWS IAM access policies and VPC network reachability at cloud scale.
- **Aerospace & Embedded Systems**: Static verification of avionics flight code avoiding arithmetic overflow and division-by-zero errors.

---

## 4. Engineering Roles & Core Technical Skills

- **Target Engineering Roles**: Formal Verification Engineer, Automated Reasoning Researcher, Cloud Security Logic Specialist, Compiler Optimization Engineer.
- **Required Core Technical Skills**: DPLL(T) Architecture, Conflict-Driven Clause Learning (Two-Watched Literals, 1UIP), Exact Rational Linear Programming (Bland's Rule), Farkas Lemma Refutation Certificates, First-Order Logic Arithmetization.

---

## 5. File Organization

| File | Purpose |
| :--- | :--- |
| [`smt_engine.py`](smt_engine.py) | Standalone propositional `CDCLSatSolver` (2WL + 1UIP) integrated with `ExactRationalSimplexLRA` (Phase-I Simplex + Farkas dual certification) via `DPLLTSmtSolver`. |
| [`test_smt_engine.py`](test_smt_engine.py) | Unit tests verifying pure LRA polyhedra, Farkas dual certificates, empty/contradictory clauses, and mixed boolean-LRA formulas. |
| [`benchmark.py`](benchmark.py) | Multi-scale benchmark evaluating pure LRA Simplex scaling and DPLL(T) theory conflict-learning throughput and peak memory. |

---

## 6. Execution Instructions

```bash
# Execute unit tests
python3 -m unittest workspace/projects/04-smt-solver/test_smt_engine.py

# Run scalability benchmark
python3 workspace/projects/04-smt-solver/benchmark.py
```
