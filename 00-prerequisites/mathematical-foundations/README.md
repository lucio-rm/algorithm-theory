# Module 00.1: Mathematical Foundations & Proof Techniques

**Stage**: `00-prerequisites`  
**Directory**: `00-prerequisites/mathematical-foundations/`

---

## 1. Overview

Algorithm design is an exact mathematical science. An algorithm without a proof of correctness is merely a heuristic, and a program without an asymptotic complexity analysis offers no guarantee of scalability. This module develops the mathematical language, proof machinery, recurrence-solving techniques, probabilistic tools, and linear-algebraic foundations required throughout `01-core-tda/` through `04-research-frontier/`.

## 2. Contents of This Module

- **[`theory/fundamentals.md`](theory/fundamentals.md)**:
  1. Propositional and Predicate Logic, Quantifier Negation, and Necessary vs. Sufficient Conditions.
  2. Fundamental Proof Techniques: Direct Proof, Contraposition, Contradiction, Counterexamples.
  3. Mathematical Induction: Weak Induction, Strong Induction, Structural Induction on Trees and Graphs.
  4. Algorithmic Correctness Proofs: Loop Invariants (Initialization, Maintenance, Termination), Exchange Arguments, and Potential Functions for Amortized Analysis.
  5. Asymptotic Notation: Formal Definitions of $O, \Omega, \Theta, o, \omega$, Limit Criteria, and Common Pitfalls.
  6. Recurrence Relations: Substitution Method (with lower-order term strengthening), Recursion Trees, the Master Theorem (with complete proof), and the Akra-Bazzi Method.
  7. Discrete Probability for Algorithms: Sample Spaces, Indicator Random Variables, Linearity of Expectation, Variance, and Concentration Inequalities (Markov, Chebyshev, Chernoff-Hoeffding).
  8. Linear Algebra Foundations for Spectral and Convex Algorithms: Vector Norms, Symmetric Matrices, Spectral Theorem, Positive Semidefinite (PSD) Matrices, and Courant-Fischer Min-Max Theorem.
- **[`exercises/problems.md`](exercises/problems.md)**: 15 graded exercises spanning **Levels 0–5** with collapsible progressive hints.
- **[`exercises/solutions.md`](exercises/solutions.md)**: Full mathematical proofs, counterexamples, and complexity derivations for all 15 exercises.
- **[`python/math_and_recurrences.py`](python/math_and_recurrences.py)**: Executable Python 3 verifier for recurrence relations, Master Theorem classification, dynamic array potential-method simulation, and Monte Carlo concentration bound experiments.

## 3. Connections to Later Modules

- **Loop Invariants & Exchange Arguments** $\longrightarrow$ [`01-core-tda/greedy/`](../../01-core-tda/greedy/) and [`01-core-tda/network-flows/`](../../01-core-tda/network-flows/)
- **Master Theorem & Akra-Bazzi** $\longrightarrow$ [`01-core-tda/divide-and-conquer/`](../../01-core-tda/divide-and-conquer/)
- **Potential Functions & Amortized Analysis** $\longrightarrow$ [`00-prerequisites/data-structures/`](../data-structures/) and [`02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/`](../../02-advanced-tda/dynamic-graph-algorithms-and-cell-probe/)
- **Indicator Variables & Chernoff Bounds** $\longrightarrow$ [`01-core-tda/randomized-algorithms/`](../../01-core-tda/randomized-algorithms/) and [`02-advanced-tda/streaming-algorithms-and-linear-sketches/`](../../02-advanced-tda/streaming-algorithms-and-linear-sketches/)
- **Linear Algebra Foundations for Spectral and Convex Algorithms** $\longrightarrow$ [`02-advanced-tda/convex-hierarchies-sdp-and-sos/`](../../02-advanced-tda/convex-hierarchies-sdp-and-sos/) and [`03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md`](../../03-beyond-tda/other-fields/spectral-graph-theory-and-geometric-layouts.md)

## 4. Mastery Verification Checklist

Before advancing past Module `00.1`, verify every competency below without external notes:

- [ ] **Quantifier Negation & Logical Equivalence**: Negate nested $\forall/\exists$ statements cleanly and distinguish necessary vs. sufficient conditions when formulating theorem hypotheses.
- [ ] **Induction & Three-Part Loop Invariants**: Prove correctness of iterative and recursive algorithms using Initialization, Maintenance, and Termination invariants alongside strong and structural induction.
- [ ] **Asymptotics & Recurrence Solving**: Prove tight $\Theta(\cdot)$ bounds via substitution (including lower-order-term strengthening), recursion trees, all three Master Theorem cases, and Akra–Bazzi integration.
- [ ] **Amortized Potential Method**: Construct valid non-negative potential functions $\Phi(D_i)$ satisfying $\Phi(D_0) = 0$ and $\hat{c}_i = c_i + \Phi(D_i) - \Phi(D_{i-1}) = O(1)$ for dynamic arrays and multi-pop stacks.
- [ ] **Probabilistic & Spectral Tools**: Derive expectation/variance via indicator random variables, apply Markov/Chebyshev/Chernoff–Hoeffding bounds, and verify symmetric PSD characterizations ($\mathbf{x}^T A \mathbf{x} \ge 0 \iff \lambda_{\min}(A) \ge 0$) via Courant–Fischer.
- [ ] **Exercise & Code Verification**: Solved all 15 problems in [`exercises/problems.md`](exercises/problems.md), audited proofs against [`exercises/solutions.md`](exercises/solutions.md), and ran `python3 -B 00-prerequisites/mathematical-foundations/python/math_and_recurrences.py`.
