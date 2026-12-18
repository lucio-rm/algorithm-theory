# Formal Verification and Program Logics — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/06-formal-verification-and-program-logics`  
**Companion Implementation**: `../formal_verification.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: DPLL Boolean Satisfiability & Unit Propagation Trace
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace the classical Davis-Putnam-Logemann-Loveland (DPLL) algorithm on a 4-variable CNF formula using Unit Propagation and Pure Literal Elimination.
- **Audit Criteria**: Decision tree branch tracking, unit clause detection, forced assignments, and backtracks.
- **Statement**:
  Consider the CNF formula $\phi = C_1 \land C_2 \land C_3 \land C_4 \land C_5$ over variables $\{x_1, x_2, x_3, x_4\}$:
  $$C_1 = (x_1 \lor x_2), \quad C_2 = (\neg x_1 \lor x_3), \quad C_3 = (\neg x_2 \lor \neg x_3), \quad C_4 = (\neg x_3 \lor x_4), \quad C_5 = (\neg x_4)$$
  1. Detect the initial unit clause and apply unit propagation.
  2. Trace all subsequent forced unit propagations until a conflict or satisfying assignment is reached.
  3. If a conflict occurs, record the backtrack step, branch on the alternative truth assignment, and find a satisfying assignment or refute satisfiability.

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Conflict-Driven Clause Learning (CDCL) & 1-UIP Conflict Analysis
- **Difficulty**: `Level 1`
- **Problem Focus**: Trace the Conflict-Driven Clause Learning (CDCL) implication graph and derive the learned clause via the First Unique Implication Point (1-UIP) cut.
- **Audit Criteria**: Implication graph construction, decision levels, antecedent resolution, 1-UIP cut detection, and non-chronological backjumping.
- **Statement**:
  In a CDCL SAT solver:
  1. Define the First Unique Implication Point (1-UIP) of an implication graph at conflict level $d$.
  2. Starting from the conflict clause $C_{\text{conf}}$, apply backward binary resolution with the antecedent clauses of literals at level $d$ until exactly one literal from level $d$ remains in the resolvent.
  3. Prove that the learned 1-UIP clause is an asserting clause (becomes unit after backjumping to the second-highest decision level in the clause).
  4. Write a Python test verifying CDCL clause learning on both satisfiable and unsatisfiable CNF instances.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: SMT Difference Logic (QF_IDL) via Negative Cycle Detection
- **Difficulty**: `Level 2`
- **Problem Focus**: Formulate the decision procedure for Quantifier-Free Integer Difference Logic ($x_i - x_j \le c$) as a negative cycle detection problem in a weighted constraint graph.
- **Audit Criteria**: Constraint graph $G = (V, E, w)$ with directed edge $x_j \xrightarrow{c} x_i$, Bellman-Ford/SPFA potential assignment, and proof that negative cycle $\iff$ unsatisfiability.
- **Statement**:
  Let $\Sigma$ be a conjunction of difference constraints $\{x_{i_k} - x_{j_k} \le c_k\}_{k=1}^m$ over real/integer variables $\{x_1, \dots, x_n\}$.
  1. Construct the weighted directed constraint graph $G_\Sigma = (V, E, w)$ where edge $(j, i)$ has weight $c$ if $x_i - x_j \le c$.
  2. Prove that $\Sigma$ is satisfiable if and only if $G_\Sigma$ contains no negative-weight directed cycles.
  3. Show that if no negative cycles exist, the shortest-path distances $d(s, v)$ from an artificial source $s$ provide a satisfying potential assignment: $x_i = d(s, i)$.
  4. Implement the difference logic solver in Python and test both feasible and infeasible systems.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Abstract Interpretation with Interval Domain & Widening
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement abstract interpretation over the Interval domain $(\mathcal{I}, \sqsubseteq, \sqcup, \sqcap)$ using the Galois connection, and synthesize loop invariants using the widening operator $\nabla$.
- **Audit Criteria**: Concrete vs abstract domain definition, Galois connection $(\alpha, \gamma)$, widening operator $[a, b] \nabla [c, d]$, and post-fixpoint verification.
- **Statement**:
  Let $\mathcal{P}(\mathbb{Z})$ be the concrete domain and $\mathcal{I} = \{[l, u] : l \in \mathbb{Z} \cup \{-\infty\}, u \in \mathbb{Z} \cup \{+\infty\}, l \le u\} \cup \{\bot\}$ the interval abstract domain.
  1. Define the abstraction function $\alpha: \mathcal{P}(\mathbb{Z}) \to \mathcal{I}$ and concretization function $\gamma: \mathcal{I} \to \mathcal{P}(\mathbb{Z})$, and verify that $(\alpha, \gamma)$ forms a Galois connection: $\alpha(S) \sqsubseteq I \iff S \subseteq \gamma(I)$.
  2. Define the Cousot-Cousot (1977) widening operator $\nabla: \mathcal{I} \times \mathcal{I} \to \mathcal{I}$:
     $$[l_1, u_1] \nabla [l_2, u_2] = [\text{if } l_2 < l_1 \text{ then } -\infty \text{ else } l_1, \text{ if } u_2 > u_1 \text{ then } +\infty \text{ else } u_1]$$
  3. Trace the abstract semantics of the loop `x = 0; while (x < 100) { x = x + 1; }` with widening and narrowing, proving convergence to the exact sound invariant $[0, 100]$.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: Symbolic Model Checking with BDDs & Computation Tree Logic (CTL)
- **Difficulty**: `Level 4`
- **Problem Focus**: Formulate the symbolic model checking algorithm for Computation Tree Logic (CTL) using Binary Decision Diagrams (BDD) to represent state sets and transition relations.
- **Audit Criteria**: BDD representation of characteristic functions, pre-image computation $\text{Pre}_\exists(S) = \exists s'. (T(s, s') \land S(s'))$, fixed-point characterizations $\mathbf{EF} \phi = \mu Z. (\phi \lor \text{Pre}_\exists(Z))$ and $\mathbf{AG} \phi = \nu Z. (\phi \land \text{Pre}_\forall(Z))$.
- **Statement**:
  In a Kripke structure $M = (S, S_0, R, L)$:
  1. Formulate the symbolic pre-image operator $\text{Pre}_\exists(P)$ for state set $P \subseteq S$.
  2. Express the CTL temporal operators $\mathbf{EX} \phi$, $\mathbf{EF} \phi$, $\mathbf{EG} \phi$, $\mathbf{AF} \phi$, and $\mathbf{AG} \phi$ as least ($\mu$) and greatest ($\nu$) fixed points of monotonic transformers on the complete boolean lattice $2^S$.
  3. Prove the Knaster-Tarski fixed-point convergence theorem on finite state spaces of size $|S| = 2^n$ in at most $2^n$ iterations.
  4. Write a Python simulator verifying a safety property $\mathbf{AG}(\neg \text{bad})$ on a 3-bit mutual exclusion protocol.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Separation Logic & The Frame Rule for Heap Verification
- **Difficulty**: `Level 5`
- **Problem Focus**: Formalize Reynolds' (2002) Separation Logic, prove the soundness of the Frame Rule, and verify in-place singly-linked list reversal without memory leaks or dangling pointers.
- **Audit Criteria**: Heap disjoint union $h_1 \perp h_2$, spatial conjunction $h \models P * Q$, small footprint reasoning, and Frame Rule $\frac{\{P\} C \{Q\}}{\{P * R\} C \{Q * R\}}$.
- **Statement**:
  Let $\text{Store} = \text{Var} \to \text{Val}$ and $\text{Heap} = \text{Loc} \rightharpoonup \text{Val}$.
  1. Define the spatial conjunction $h \models P * Q \iff \exists h_1, h_2 : h = h_1 \uplus h_2 \land h_1 \models P \land h_2 \models Q$.
  2. Prove the soundness of the **Frame Rule**:
     $$\frac{\{P\} C \{Q\}}{\{P * R\} C \{Q * R\}} \quad (\text{where } \text{Modifies}(C) \cap \text{FreeVars}(R) = \emptyset)$$
  3. Inductively define the linked list predicate $\text{list}(p, [\alpha])$ on heaps.
  4. Formally verify the in-place linked-list reversal program:
     $$\{\text{list}(i, \alpha) * \text{list}(j, \beta)\} \quad \text{while } (i \ne \text{null}) \{ k = i.\text{next}; i.\text{next} = j; j = i; i = k; \} \quad \{\text{list}(j, \text{rev}(\alpha) \cdot \beta)\}$$

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Decidability Frontiers of Separation Logic with Arithmetic
- **Difficulty**: `Level 6`
- **Problem Focus**: Investigate the decidability boundary between Separation Logic with inductive predicates and Presburger arithmetic (Berdine et al. 2004, Brotherston et al. 2014, Le et al. 2022).
- **Audit Criteria**: Symbolic heaps, satisfiability and entailment problems ($P \vdash Q$), undecidability proof for general inductive predicates with arithmetic, and the decidable fragment of bounded tree-width separation logics.
- **Statement**:
  Consider Symbolic Heap Separation Logic formulas: $\Pi \land \Sigma$, where $\Pi$ is a pure first-order constraint and $\Sigma = l_1 \mapsto v_1 * \dots * l_k \mapsto v_k$ is a spatial formula.
  1. Define the entailment checking problem $P \vdash Q$ in Separation Logic.
  2. Prove that entailment checking is undecidable when general user-defined inductive predicates are combined with linear integer arithmetic (reduction from Two-Counter Minsky Machines).
  3. Survey the decidable fragment of Berdine, Calcagno, and O'Hearn (2004) for singly-linked lists without arithmetic ($O(n \log n)$ complexity).
  4. Write a Python symbolic heap verifier checking spatial disjointness and points-to assertions for concrete memory graphs.
