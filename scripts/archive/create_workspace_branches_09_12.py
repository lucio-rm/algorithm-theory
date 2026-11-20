#!/usr/bin/env python3
"""
create_workspace_branches_09_12.py
Creates student exercise workspaces for Branches 09-12 in workspace/my-solutions/03-beyond-tda/
"""

import os

FILES = {
    "workspace/my-solutions/03-beyond-tda/09-proof-complexity-exercises.md": r"""# Student Exercise Workspace: Proof Complexity & Interactive Proofs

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
$$F = \\{ (x \\lor y), (\\neg x \\lor y), (x \\lor \\neg y), (\\neg x \\lor \\neg y \\lor z), (\\neg x \\lor \\neg y \\lor \\neg z), (x \\lor y \\lor z), (x \\lor y \\lor \\neg z) \\}$$
1. Construct a complete Resolution refutation deriving the empty clause $\\square$.
2. Represent the refutation as a directed acyclic graph (DAG) where leaves are initial clauses, internal nodes are resolvents labeled by the pivot variable, and the sink is $\\square$. Determine the size and width of your refutation.

### My Derivation & Proof Scratchpad
```markdown
[Write your clause resolution steps and DAG structure here]
```

### Self-Check Rubric
- [ ] Explicitly state pivot variable at each resolution step: $\\frac{C_1 \\lor x \\quad C_2 \\lor \\neg x}{C_1 \\lor C_2}$.
- [ ] Count total clauses derived (proof size).
- [ ] Check maximal clause length (proof width).

---

## Exercise 2 (Level 1 — Foundational: Formulation and Width of the Pigeonhole Principle)
*Topic: The Pigeonhole Principle & Width Lower Bounds*

### Problem Statement
The Pigeonhole Principle $\\text{PHP}_n^{n+1}$ asserts that $n+1$ pigeons cannot be placed into $n$ holes such that every hole contains at most one pigeon.
1. Formulate $\\text{PHP}_n^{n+1}$ as a CNF formula using variables $p_{i, j}$ ($1 \\le i \\le n+1, 1 \\le j \\le n$).
2. Prove that every Resolution refutation of $\\text{PHP}_n^{n+1}$ must contain a clause of width at least $\\frac{n^2}{8}$.

### My Derivation & Proof Scratchpad
```markdown
[Write your CNF encoding and width lower bound argument here]
```

### Self-Check Rubric
- [ ] Correctly encode pigeon clauses $\\bigvee_{j=1}^n p_{i, j}$ and hole-exclusion clauses $(\\neg p_{i, j} \\lor \\neg p_{k, j})$.
- [ ] Apply Ben-Sasson & Wigderson width-size relation: $S(F \\vdash \\square) = \\exp\\left(\\Omega\\left(\\frac{(w(F \\vdash \\square) - w(F))^2}{n}\\right)\\right)$.

---

## Exercise 3 (Level 2 — Interactive Proofs: Graph Non-Isomorphism Protocol & Soundness)
*Topic: Arthur-Merlin Protocols & Private Coins*

### Problem Statement
Let $G_1 = (V, E_1)$ and $G_2 = (V, E_2)$ be two graphs. Define $\\text{GNI} = \\{ (G_1, G_2) : G_1 \\not\\cong G_2 \\}$.
1. Formulate the Goldwasser–Micali–Rackoff private-coin interactive protocol for $\\text{GNI}$.
2. Formally prove that the protocol achieves perfect completeness ($c = 1$) and soundness error $s \\le \\frac{1}{2}$.
3. Show how sequential repetition can reduce the soundness error to $\\le 2^{-k}$.

### My Derivation & Proof Scratchpad
```markdown
[Write your protocol specification and probabilistic error bounds here]
```

### Self-Check Rubric
- [ ] Verifier chooses random bit $b \\in \\{1, 2\\}$ and random permutation $\\pi \\in S_n$, sending $H = \\pi(G_b)$.
- [ ] Show prover can distinguish isomorphic classes if $G_1 \\not\\cong G_2$.
- [ ] Show prover has success probability exactly $1/2$ if $G_1 \\cong G_2$.

---

## Exercise 4 (Level 3 — Algebraic Verification: Sum-Check Over Finite Fields)
*Topic: The Lund-Fortnow-Karloff-Nisan (LFKN) Sum-Check Protocol*

### Problem Statement
Let $\\mathbb{F}_{101}$ be the finite field modulo 101. Consider $P(x_1, x_2, x_3) = 2 x_1 x_2 x_3 + 3 x_1^2 x_2 + 5 x_3 \\pmod{101}$.
1. Compute the claim $H = \\sum_{b_1 \\in \\{0, 1\\}} \\sum_{b_2 \\in \\{0, 1\\}} \\sum_{b_3 \\in \\{0, 1\\}} P(b_1, b_2, b_3) \\pmod{101}$.
2. Trace Round 1 of the Sum-Check protocol: formulate the univariate polynomial $s_1(x_1)$ and the verifier's check $s_1(0) + s_1(1) \\equiv H$.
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
2. Define the pseudo-expectation operator $\\tilde{\\mathbb{E}}$ and prove equivalence to the Goemans-Williamson SDP relaxation.

### My Derivation & Proof Scratchpad
```markdown
[Write your pseudo-expectation definition and Gram matrix equivalence here]
```

---

## Exercise 6 (Level 5 — Research Frontier: The Dinur Expander Random Walk Gap Amplification Lemma)
*Topic: Combinatorial PCP & Expander Random Walk Amplification*

### Problem Statement
Let $G = (V, E)$ be a $d$-regular expander with $\\lambda(G) \\le \\lambda_0 < 1$. Let $\\text{UNSAT}(G) = \\epsilon$.
1. State the Expander Random Walk Hitting Theorem.
2. Prove that on the powered graph $G^t$, the fraction of unsatisfied edges satisfies $\\text{UNSAT}(G^t) \\ge C \\sqrt{t} \\cdot \\epsilon$.

### My Derivation & Proof Scratchpad
```markdown
[Write your expander random walk hitting lemma proof here]
```
""",

    "workspace/my-solutions/03-beyond-tda/10-statistical-physics-exercises.md": """# Student Exercise Workspace: Statistical Physics & Random Structures

**Branch**: Multiverse Branch 10 (`PHYS`)  
**Primary Monograph**: [`10-statistical-physics-and-random-structures.md`](../../../03-beyond-tda/branches/10-statistical-physics-and-random-structures.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 09 (Randomized Algorithms & Tail Bounds)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your partition functions, transfer matrix derivations, coupling arguments, and spectral gap calculations. Once completed, compare your solutions against Section 7 of [`10-statistical-physics-and-random-structures.md`](../../../03-beyond-tda/branches/10-statistical-physics-and-random-structures.md).

---

## Exercise 1 (Level 0 — Warmup: Gibbs Measure & Partition Function of the 1D Ising Chain)
*Topic: Transfer Matrix Method & Free Energy*

### Problem Statement
Consider a 1D periodic Ising chain $\\sigma \\in \\{-1, +1\\}^n$ with Hamiltonian $\\mathcal{H}(\\sigma) = -J \\sum_{i=1}^n \\sigma_i \\sigma_{i+1} - h \\sum_{i=1}^n \\sigma_i$.
1. Construct the $2 \\times 2$ transfer matrix $T$ such that $Z_n = \\operatorname{Tr}(T^n)$.
2. Compute the eigenvalues $\\lambda_+, \\lambda_-$ and find the free energy density $f(\\beta) = -\\lim_{n \\to \\infty} \\frac{1}{\\beta n} \\ln Z_n$.

### My Derivation & Proof Scratchpad
```markdown
[Write your transfer matrix formulation and eigenvalue derivations here]
```

---

## Exercise 2 (Level 1 — Foundational: Symmetric Lovász Local Lemma on $k$-SAT)
*Topic: The Probabilistic Method & Dependency Graphs*

### Problem Statement
Let $\\Phi$ be a $k$-CNF formula where each variable appears in at most $L$ clauses.
1. Determine the maximum degree $d$ of the dependency graph $G_\\Phi$.
2. Apply the Symmetric Lovász Local Lemma ($e \\cdot p \\cdot (d + 1) \\le 1$) to prove that if $L \\le \\frac{2^k}{e \\cdot k} - 1$, then $\\Phi$ is satisfiable.

### My Derivation & Proof Scratchpad
```markdown
[Write your dependency bound and LLL calculation here]
```

---

## Exercise 3 (Level 2 — Application: Path Coupling on the Hard-Core Model)
*Topic: Markov Chain Monte Carlo & Bubley-Dyer Path Coupling*

### Problem Statement
Consider the hard-core lattice gas on graph $G$ with max degree $\\Delta$ and fugacity $\\lambda > 0$.
1. Set up the Bubley-Dyer path coupling for single-site Glauber dynamics.
2. Prove that if $\\lambda < \\frac{1}{\\Delta - 1}$, the mixing time satisfies $t_{\\text{mix}}(\\epsilon) = O(n \\ln(n/\\epsilon))$.

### My Derivation & Proof Scratchpad
```markdown
[Write your metric coupling and contraction factor proof here]
```

---

## Exercise 4 (Level 3 — Analysis: Conductance and Spectral Gap of the Hypercube Random Walk)
*Topic: Cheeger's Inequality & Canonical Paths*

### Problem Statement
Consider the lazy random walk on the $n$-dimensional hypercube $\\{0, 1\\}^n$.
1. Prove by canonical path routing that the conductance satisfies $\\Phi_* = \\frac{1}{n}$.
2. Apply Cheeger's inequality $\\frac{\\Phi_*^2}{2} \\le \\gamma \\le 2\\Phi_*$ to bound the spectral gap.

### My Derivation & Proof Scratchpad
```markdown
[Write your canonical path congestion bound here]
```

---

## Exercise 5 (Level 4 — Synthesis: Moser-Tardos Witness Tree Analysis via Entropy Compression)
*Topic: Algorithmic LLL & Galton-Watson Branching Processes*

### Problem Statement
In the Moser-Tardos Resample algorithm:
1. Define a witness tree $\\tau$ for an execution log.
2. Prove that the probability that a fixed witness tree appears in the log is at most $\\prod_{v \\in V(\\tau)} p(A_v)$.
3. Use Galton-Watson branching bounds to prove expected termination in $O(m)$ steps.

### My Derivation & Proof Scratchpad
```markdown
[Write your witness tree lemma and branching process bound here]
```

---

## Exercise 6 (Level 5 — Research Frontier: Overlap Gap Property in Random Independent Sets)
*Topic: Replica Symmetry Breaking & Algorithmic Phase Transitions*

### Problem Statement
In random graphs $G(n, d/n)$, consider independent sets of size $k = \\alpha n$.
1. Compute the second moment of the number of pairs of independent sets with overlap intersection $r = |I_1 \\cap I_2| / n$.
2. Prove that the overlap distribution exhibits a forbidden gap $(r_1, r_2)$, and explain why this rules out all local stable search algorithms.

### My Derivation & Proof Scratchpad
```markdown
[Write your second moment overlap derivation and OGP obstruction proof here]
```
""",

    "workspace/my-solutions/03-beyond-tda/11-continuous-opt-exercises.md": """# Student Exercise Workspace: Continuous Optimization & Information Geometry

**Branch**: Multiverse Branch 11 (`OPT`)  
**Primary Monograph**: [`11-continuous-optimization-and-information-geometry.md`](../../../03-beyond-tda/branches/11-continuous-optimization-and-information-geometry.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 05 (Linear Programming & Polyhedra)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your Hessian evaluations, Riemannian gradient derivations, and Wasserstein gradient flow proofs. Once completed, compare your derivations against Section 7 of [`11-continuous-optimization-and-information-geometry.md`](../../../03-beyond-tda/branches/11-continuous-optimization-and-information-geometry.md).

---

## Exercise 1 (Level 0 — Warmup: Verification of Self-Concordance for Logarithmic Barrier)
*Topic: Nesterov-Nemirovski Interior-Point Foundations*

### Problem Statement
Let $Q = \\{x \\in \\mathbb{R}^n : a_i^T x < b_i, i = 1, \\dots, m\\}$. Define $F(x) = -\\sum_{i=1}^m \\ln(b_i - a_i^T x)$.
1. Compute the gradient $\\nabla F(x)$ and Hessian $\\nabla^2 F(x)$.
2. Prove that $F$ is a standard self-concordant barrier parameter $\\nu = m$:
   $$|D^3 F(x)[h, h, h]| \\le 2 \\|h\\|_{\\nabla^2 F(x)}^3$$

### My Derivation & Proof Scratchpad
```markdown
[Write your directional derivative calculations and Cauchy-Schwarz bound here]
```

---

## Exercise 2 (Level 1 — Foundational: Damped Newton Step Contraction)
*Topic: Affine-Invariant Newton Decrement & Quadratic Convergence*

### Problem Statement
Let $\\lambda(x) = \\sqrt{\\nabla f(x)^T [\\nabla^2 f(x)]^{-1} \\nabla f(x)}$ be the Newton decrement of a self-concordant function $f$.
Define the damped Newton step $x_+ = x - \\frac{1}{1 + \\lambda(x)} [\\nabla^2 f(x)]^{-1} \\nabla f(x)$.
1. Prove that $f(x_+) \\le f(x) - \\omega(\\lambda(x))$ where $\\omega(t) = t - \\ln(1 + t)$.
2. Conclude quadratic convergence $\\lambda(x_+) \\le 2 \\lambda(x)^2$ when $\\lambda(x) < 1/4$.

### My Derivation & Proof Scratchpad
```markdown
[Write your integral bound and quadratic contraction proof here]
```

---

## Exercise 3 (Level 2 — Application: Riemannian Gradient and QR Retraction on the Stiefel Manifold)
*Topic: Optimization on Smooth Matrix Manifolds*

### Problem Statement
Consider the Stiefel manifold $\\mathrm{St}(p, n) = \\{X \\in \\mathbb{R}^{n \\times p} : X^T X = I_p\\}$ under canonical inner product $\\langle A, B \\rangle = \\operatorname{tr}(A^T B)$.
1. Formulate the tangent space $T_X \\mathrm{St}(p, n)$ and show the orthogonal projection $\\mathcal{P}_X(Z) = Z - X \\operatorname{sym}(X^T Z)$.
2. Derive the Riemannian gradient $\\operatorname{grad} f(X)$ in terms of the Euclidean gradient $\\nabla f(X)$.
3. Formulate the QR retraction $R_X(\\xi) = \\mathrm{qf}(X + \\xi)$.

### My Derivation & Proof Scratchpad
```markdown
[Write your tangent space projection and QR retraction formula here]
```

---

## Exercise 4 (Level 3 — Analysis: Mirror Descent via the Bregman Three-Point Identity)
*Topic: Non-Euclidean First-Order Methods*

### Problem Statement
Let $D_\\psi(x, y) = \\psi(x) - \\psi(y) - \\langle \\nabla \\psi(y), x - y \\rangle$ be the Bregman divergence.
1. State and prove the Bregman Three-Point Identity:
   $$D_\\psi(x, y) + D_\\psi(y, z) - D_\\psi(x, z) = \\langle \\nabla \\psi(z) - \\nabla \\psi(y), x - y \\rangle$$
2. Prove the $O(1/\\sqrt{T})$ convergence rate of Mirror Descent on non-smooth convex objectives.

### My Derivation & Proof Scratchpad
```markdown
[Write your telescoping proof and convergence bound here]
```

---

## Exercise 5 (Level 4 — Synthesis: Natural Gradient as Steepest Descent under Infinitesimal KL Divergence)
*Topic: Amari Information Geometry & Fisher Information Metric*

### Problem Statement
Let $\\mathcal{S} = \\{p_\\theta : \\theta \\in \\Theta\\}$ be a parametric statistical manifold.
1. Prove that the second-order Taylor expansion of $D_{\\mathrm{KL}}(p_\\theta \\| p_{\\theta + d\\theta}) = \\frac{1}{2} d\\theta^T I(\\theta) d\\theta + O(\\|d\\theta\\|^3)$ where $I(\\theta)$ is the Fisher Information Matrix.
2. Prove that the steepest descent direction under constraint $D_{\\mathrm{KL}}(p_\\theta \\| p_{\\theta + d\\theta}) = \\epsilon$ is proportional to $\\tilde{\\nabla} \\mathcal{L}(\\theta) = I(\\theta)^{-1} \\nabla \\mathcal{L}(\\theta)$.

### My Derivation & Proof Scratchpad
```markdown
[Write your Fisher matrix expansion and Lagrange multiplier derivation here]
```

---

## Exercise 6 (Level 5 — Research Frontier: Fokker–Planck as the $W_2$-Wasserstein Gradient Flow of Free Energy)
*Topic: Otto Calculus & Jordan-Kinderlehrer-Otto (JKO) Scheme*

### Problem Statement
Endow the space of probability distributions $\\mathcal{P}_2(\\mathbb{R}^d)$ with the 2-Wasserstein metric $W_2$.
Define the free energy functional $\\mathcal{F}(\\rho) = \\int \\rho(x) V(x) dx + \\sigma^2 \\int \\rho(x) \\ln \\rho(x) dx$.
1. Show that the first variation is $\\frac{\\delta \\mathcal{F}}{\\delta \\rho} = V(x) + \\sigma^2 (\\ln \\rho(x) + 1)$.
2. Prove via the continuity equation $\\partial_t \\rho - \\nabla \\cdot (\\rho v) = 0$ that the Wasserstein gradient flow $\\partial_t \\rho = \\nabla \\cdot (\\rho \\nabla \\frac{\\delta \\mathcal{F}}{\\delta \\rho})$ recovers the Fokker-Planck equation:
   $$\\partial_t \\rho = \\nabla \\cdot (\\rho \\nabla V) + \\sigma^2 \\Delta \\rho$$

### My Derivation & Proof Scratchpad
```markdown
[Write your Otto calculus derivation and continuity equation connection here]
```
""",

    "workspace/my-solutions/03-beyond-tda/12-formal-verification-exercises.md": """# Student Exercise Workspace: Formal Verification & Automated Reasoning

**Branch**: Multiverse Branch 12 (`VERIF`)  
**Primary Monograph**: [`12-formal-verification-and-automated-reasoning.md`](../../../03-beyond-tda/branches/12-formal-verification-and-automated-reasoning.md)  
**Nexus Point on Sacred Spine**: Stage 00, Topic 01 (Proof Techniques & Mathematical Foundations)  
**Status**: Ready for Student Work  

---

## Instructions
Work through each of the 6 graded exercises below in your personal study notebook or directly in this file. Write out your Hoare triples, abstract interpretation fixed points, DPLL(T) conflict explanations, and separation logic proofs. Once completed, compare your solutions against Section 7 of [`12-formal-verification-and-automated-reasoning.md`](../../../03-beyond-tda/branches/12-formal-verification-and-automated-reasoning.md).

---

## Exercise 1 (Level 0 — Warmup: Verification Conditions for Integer Square Root via Floyd-Hoare Logic)
*Topic: Axiomatic Semantics & Hoare Triples*

### Problem Statement
Consider the imperative program computing $r = \\lfloor \\sqrt{n} \\rfloor$:
```python
r = 0
while (r + 1) * (r + 1) <= n:
    r = r + 1
```
1. Formulate a suitable loop invariant $I(r, n)$.
2. Prove the three verification conditions: Initial Condition, Invariance, and Postcondition ($r^2 \\le n < (r+1)^2$).

### My Derivation & Proof Scratchpad
```markdown
[Write your loop invariant and verification condition proofs here]
```

---

## Exercise 2 (Level 1 — Foundational: Abstract Interpretation over the Interval Lattice with Widening and Narrowing)
*Topic: Cousot Galois Connections & Fixed-Point Acceleration*

### Problem Statement
Consider the program:
```python
x = 0
while x < 1000:
    x = x + 2
```
1. Set up the abstract semantic equation over the interval lattice $\\mathcal{L} = (\\{[a, b] : a \\le b\\} \\cup \\{\\bot\\}, \\sqsubseteq)$.
2. Perform iterative abstract interpretation with the standard widening operator $\\nabla$ to guarantee finite convergence.
3. Apply the narrowing operator $\\Delta$ to recover the precise bound $x \\in [1000, 1001]$.

### My Derivation & Proof Scratchpad
```markdown
[Write your interval fixed-point iterations, widening, and narrowing steps here]
```

---

## Exercise 3 (Level 2 — Application: Conflict-Driven Theory Propagation in DPLL(T) with Difference Logic)
*Topic: Satisfiability Modulo Theories (SMT) Architecture*

### Problem Statement
Consider Difference Logic constraints: $x_1 - x_2 \\le 1, x_2 - x_3 \\le 2, x_3 - x_1 \\le -4$.
1. Construct the constraint digraph $G_\\phi$.
2. Trace Bellman-Ford / negative-cycle detection to generate the minimal unsatisfiable core.
3. Formulate the theory conflict clause learned by the SAT solver.

### My Derivation & Proof Scratchpad
```markdown
[Write your constraint graph, negative cycle derivation, and learned clause here]
```

---

## Exercise 4 (Level 3 — Advanced: Separation Logic Proof of In-Place Linked List Reversal)
*Topic: Reynolds-O'Hearn Separation Logic & The Frame Rule*

### Problem Statement
Let $\\operatorname{list}(p, \\alpha)$ define a singly linked list with sequence $\\alpha$.
Prove the partial correctness of in-place list reversal using Separation Logic:
$$\\{ \\operatorname{list}(p, \\alpha) \\} \\; \\operatorname{reverse}(p) \\; \\{ \\operatorname{list}(\\text{ret}, \\alpha^R) \\}$$

### My Derivation & Proof Scratchpad
```markdown
[Write your separating conjunction invariant and spatial frame rule application here]
```

---

## Exercise 5 (Level 4 — Synthesis: Nelson-Oppen Combination of EUF and Linear Real Arithmetic)
*Topic: Convex Theory Combination & Equality Sharing*

### Problem Statement
Consider the quantifier-free formula $\\phi = (f(x) - f(y) > 0) \\land (x + y \\le 0) \\land (x - y \\ge 0) \\land (y \\ge 0)$.
1. Purify $\\phi$ into separate signatures $\\Sigma_1 = \\{f\\}$ (EUF) and $\\Sigma_2 = \\{0, +, -, \\le\\}$ (LRA).
2. Trace the Nelson-Oppen equality exchange until finding a conflict.

### My Derivation & Proof Scratchpad
```markdown
[Write your purification variables and shared equality deductions here]
```

---

## Exercise 6 (Level 5 — Research Frontier: Intuitionistic Logic, Double-Negation Elimination Non-Inhabitation, and CPS Translation in Type Theory)
*Topic: Curry-Howard Isomorphism & Constructive Proof Theory*

### Problem Statement
In intuitionistic type theory (constructive logic):
1. Prove using Kripke semantics or normal forms that Double Negation Elimination $\\neg \\neg A \\to A$ is not inhabitable.
2. Formulate Gödel's double-negation translation and explain its connection to Continuation-Passing Style (CPS) in functional programming.

### My Derivation & Proof Scratchpad
```markdown
[Write your non-inhabitation argument and CPS term translation here]
```
"""
}

for path, content in FILES.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Created: {path}")

print("All 4 student exercise workspaces created successfully!")
