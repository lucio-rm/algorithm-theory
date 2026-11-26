# Practical Project 04: SMT DPLL(T) Decision Procedure Engine for Linear Real Arithmetic

**Identifier**: `smt-decision-engine`  
**Project Tier**: `Advanced`  
**Difficulty**: `Level 4`  
**Estimated Hours**: `12 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 06 — Formal Verification & Program Logics (`03-verif`)](../../../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md) × [Stage 01 — Backtracking (`01-bt`)](../../../01-core-tda/backtracking/README.md) × [Stage 01 — Linear Programming (`01-lp`)](../../../01-core-tda/linear-programming/README.md)  
**Two-Month Roadmap Subset**: `Post-Two-Month Track (Weeks 13–16)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Automated formal verification of cloud access-control policies, static program analyzers, and safety-critical avionics code requires **Satisfiability Modulo Theories (SMT)** decision procedures. Pure propositional SAT solvers cannot directly reason about arithmetic inequalities or physical bounds (e.g., $x \le y + 4 \lor v \ge 340$), while pure LP solvers cannot handle disjunctive Boolean structure.

This project implements a complete **DPLL(T) SMT solver** for **Quantifier-Free Linear Real Arithmetic ($\text{QF\_LRA}$)** combining a standalone Conflict-Driven Clause Learning (CDCL) SAT engine (`CDCLSatSolver`) with an exact rational Phase-I Simplex theory solver (`ExactRationalSimplexLRA`) inside `DPLLTSmtSolver`.

---

## 2. Mathematical Foundations & Algorithms

### 2.1 DPLL(T) Architecture

```text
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
  Model      ~(c_1 /\ c_2 /\ ... /\ c_k)
             via Farkas Dual & backjump in CDCL
```

### 2.2 Formal Theorems & Tableau Invariants
1. **CDCL with Two-Watched Literals (2WL) & 1-UIP Backjumping (`CDCLSatSolver`)**:
   - **Invariant**: Every non-unit learned or input clause watches two non-falsified literals; unit propagation only visits clauses whose watched literal becomes `False`, achieving amortized sub-clause-length inspection on assignment flips.
   - **1-UIP Conflict Resolution**: Traversing the implication graph backward from a falsified clause until a single literal remains at the current decision level yields an asserting conflict clause guaranteed to trigger unit propagation immediately after non-chronological backjumping.
2. **Exact Rational Phase-I Simplex & Bland's Rule (`ExactRationalSimplexLRA`)**:
   - **Exact Arithmetic**: Every coefficient uses `fractions.Fraction`, eliminating IEEE-754 floating-point drift, false feasibility, and round-off cycling.
   - **Bland's Anti-Cycling Theorem**: Selecting the entering non-basic variable and leaving basic variable with smallest variable index guarantees finite termination even on degenerate tableaux.
3. **Farkas' Lemma Refutation Certificates (`verify_farkas_certificate`)**:
   - **Theorem (Farkas' Lemma for $Ax \le b$)**: Either $\exists x \in \mathbb{Q}^n$ with $Ax \le b$, or there exists a dual vector $y \in \mathbb{Q}_{\ge 0}^m$ satisfying:
     $$y \ge 0, \qquad y^T A = 0, \qquad y^T b < 0.$$
   - Extracting the strictly positive support $\{i : y_i > 0\}$ isolates a minimal or narrowed **unsatisfiable core** ($T$-conflict lemma) so `DPLLTSmtSolver` rules out entire families of conflicting Boolean assignments in a single learned clause.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Microsoft Research (`Z3` Theorem Prover)** | Automated Reasoning & Program Verification | Industrial DPLL(T) SMT engine powering Dafny, Boogie, and symbolic execution via dual-simplex LRA/LIA theory solvers and Farkas conflict explanation (de Moura & Bjørner, *TACAS* 2008). |
| **Amazon Web Services (`Zelkova`)** | Cloud IAM & Security Policy Reasoning | Encodes IAM access-control conditions, CIDR network blocks, and numeric constraints into SMT queries to verify public-access properties across AWS accounts (Backes et al., *FMCAD* 2018). |
| **AbsInt / Airbus (`Astrée` Static Analyzer)** | Aerospace Flight-Control Verification | Uses exact linear-arithmetic abstract domains and relational polytope/simplex checks to prove absence of runtime overflows and division-by-zero in fly-by-wire C code (Cousot et al., *ESOP* 2005). |

**Systems Engineering Trade-Offs**: `fractions.Fraction` provides exact rational soundness without catastrophic cancellation, at the cost of arbitrary-precision numerator/denominator growth over long pivot chains. Production SMT engines (`Z3`, `CVC5`, Dutertre & de Moura 2006) use machine-integer fast paths with arbitrary-precision GMP rationals (`mpq_t`) and incremental tableau backtracking (`push`/`pop`) to amortize basis factorizations across DPLL(T) restarts.

**Primary Literature**:
- Nieuwenhuis, R., Oliveras, A., & Tinelli, C. (2006). *Solving SAT and SAT modulo theories: From an abstract Davis–Putnam–Logemann–Loveland procedure to DPLL(T)*. Journal of the ACM, 53(6), 937–977.
- de Moura, L., & Bjørner, N. (2008). *Z3: An efficient SMT solver*. Tools and Algorithms for the Construction and Analysis of Systems (*TACAS* 2008), 337–340.
- Backes, J., Bolignano, P., Cook, B., Dodge, C., Gacek, A., Luckow, K., ... & Whalen, M. (2018). *Semantic-based automated reasoning for AWS access policies using SMT*. *FMCAD* 2018.
- Cousot, P., Cousot, R., Feret, J., Mauborgne, L., Miné, A., Monniaux, D., & Rival, X. (2005). *The ASTRÉE analyzer*. *ESOP* 2005, LNCS 3444, 21–30.

---

## 4. Testing Strategy

Automated verification in [`test_smt_engine.py`](test_smt_engine.py) (`TestSMTEngine`) covers all four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) validation tiers:

1. **Smoke / Minimal Inputs**: `test_empty_clause_and_contradictory_units` checks empty clauses `[]`, single contradictory unit clauses `[1], [-1]`, duplicate literals within clauses, and dynamic variable auto-grow in both `CDCLSatSolver` and `DPLLTSmtSolver`.
2. **Differential / Oracle Baseline Comparison**: `test_pure_lra_feasible` checks exact rational satisfaction of every constraint on a 2D polyhedron; `test_smt_dpll_t_satisfiable` and `test_smt_dpll_t_unsatisfiable` validate mixed Boolean-arithmetic formulas against hand-verified ground-truth satisfiability.
3. **Boundary & Pathological Cases**: `test_pure_lra_infeasible` tests conflicting bounds ($x \le 1 \land x \ge 2$); `test_farkas_dual_certificate_infeasible_system` injects irrelevant constraints on auxiliary variable $z$ alongside a 3-constraint $(x, y)$ core contradiction and confirms redundant constraints receive zero dual weight.
4. **Structural Invariants**: `verify_farkas_certificate` algebraically certifies $y \ge 0$, $y^T A = 0$, and $y^T b < 0$ in exact `Fraction` arithmetic, confirming `last_farkas_dual` isolates the minimal conflict core `{1, 2, 3}`.

```bash
python3 -B -m unittest workspace/projects/04-smt-solver/test_smt_engine.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) profiles two scaling regimes with `tracemalloc` peak memory (KB) and wall-clock runtime (`ms`):
- **Part 1 — Pure LRA Hypercube Polytope Feasibility**: Exact rational Simplex over $N \in \{4, 8, 16, 24, 32, 48\}$ variables (`2N + 1` constraints), reporting `Time / N^3 (s)` convergence.
- **Part 2 — DPLL(T) Mixed Boolean-LRA Conflict Learning**: Evaluates $k \in \{4, 8, 12, 16, 20\}$ disjunctive pairs (`4k` atoms, `3k` clauses) where CDCL triggers 3-atom Farkas $T$-conflicts to learn theory lemmas, reporting `Time / k^2 (s)` and peak KB.

```bash
python3 -B workspace/projects/04-smt-solver/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`6/6` tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | CDCL 2WL/1UIP solves SAT/UNSAT including empty/duplicate clauses; Exact Rational Simplex handles free/negative variables cleanly; `verify_farkas_certificate` passes $y \ge 0, y^T A = 0, y^T b < 0$. |
| **Asymptotic & Empirical Scaling** | 25 | Polynomial scaling verified across Part 1 ($N \le 48$) and Part 2 ($k \le 20$) without exponential propositional thrashing or memory blowup. |
| **Mathematical Documentation & Proofs** | 20 | Clear exposition of DPLL(T) theory propagation/conflict learning, Bland's finite-termination rule, and Farkas duality for minimal UNSAT core extraction. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only using `fractions.Fraction`, typed signatures, clean handling of variable splitting and non-chronological backjumping. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`smt_engine.py`](smt_engine.py): Complete `CDCLSatSolver`, `LinearConstraint`, `ExactRationalSimplexLRA`, `verify_farkas_certificate`, and `DPLLTSmtSolver`.
- [ ] [`test_smt_engine.py`](test_smt_engine.py): Passing `unittest` suite across all 6 unit tests.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 scaling log for pure LRA and DPLL(T) conflict learning.
- [ ] Short analytical note tracing a 1-UIP conflict clause learned from a Farkas dual certificate in `test_smt_dpll_t_unsatisfiable`.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: DPLL(T) theory combination, CDCL 2WL propagation & 1-UIP resolution, exact rational Phase-I Simplex, Farkas Lemma dual certificate extraction.
- **Systems Engineering Skills**: Arbitrary-precision rational tableau management (`fractions.Fraction`), clause-database backjumping state management, memory/latency profiling via `tracemalloc`.
- **Related Engineering Domains**: Formal verification tooling, cloud security policy analysis, static program analyzers, compiler verification passes.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Post-Two-Month Track (Weeks 13–16, Advanced Tier)** — follow-on capstone after completing core Stage 00–03 foundations in Weeks 1–8.
- **Prerequisites**: [`01-core-tda/backtracking/`](../../../01-core-tda/backtracking/README.md) (`01-bt`), [`01-core-tda/linear-programming/`](../../../01-core-tda/linear-programming/README.md) (`01-lp`), [`03-beyond-tda/branches/06-formal-verification-and-program-logics/`](../../../03-beyond-tda/branches/06-formal-verification-and-program-logics/README.md) (`03-verif`).

| File | Purpose |
| :--- | :--- |
| [`smt_engine.py`](smt_engine.py) | Standalone `CDCLSatSolver` (2WL + 1UIP), `ExactRationalSimplexLRA` (Bland's rule + Farkas duals), and `DPLLTSmtSolver`. |
| [`test_smt_engine.py`](test_smt_engine.py) | 6 unit tests verifying pure LRA polyhedra, Farkas dual certificates, edge clauses, and mixed Boolean-LRA formulas. |
| [`benchmark.py`](benchmark.py) | Multi-scale benchmark evaluating pure LRA Simplex scaling and DPLL(T) theory conflict-learning throughput and peak memory. |

```bash
# Execute unit tests
python3 -B -m unittest workspace/projects/04-smt-solver/test_smt_engine.py -v

# Run scalability benchmark
python3 -B workspace/projects/04-smt-solver/benchmark.py
```
