# Student Exercise Workspace: Formal Verification & Automated Reasoning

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
Consider the imperative program computing $r = \lfloor \sqrt{n} \rfloor$:
```python
r = 0
while (r + 1) * (r + 1) <= n:
    r = r + 1
```
1. Formulate a suitable loop invariant $I(r, n)$.
2. Prove the three verification conditions: Initial Condition, Invariance, and Postcondition ($r^2 \le n < (r+1)^2$).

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
1. Set up the abstract semantic equation over the interval lattice $\mathcal{L} = (\{[a, b] : a \le b\} \cup \{\bot\}, \sqsubseteq)$.
2. Perform iterative abstract interpretation with the standard widening operator $\nabla$ to guarantee finite convergence.
3. Apply the narrowing operator $\Delta$ to recover the precise bound $x \in [1000, 1001]$.

### My Derivation & Proof Scratchpad
```markdown
[Write your interval fixed-point iterations, widening, and narrowing steps here]
```

---

## Exercise 3 (Level 2 — Application: Conflict-Driven Theory Propagation in DPLL(T) with Difference Logic)
*Topic: Satisfiability Modulo Theories (SMT) Architecture*

### Problem Statement
Consider Difference Logic constraints: $x_1 - x_2 \le 1, x_2 - x_3 \le 2, x_3 - x_1 \le -4$.
1. Construct the constraint digraph $G_\phi$.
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
Let $\operatorname{list}(p, \alpha)$ define a singly linked list with sequence $\alpha$.
Prove the partial correctness of in-place list reversal using Separation Logic:
$$\{ \operatorname{list}(p, \alpha) \} \; \operatorname{reverse}(p) \; \{ \operatorname{list}(\text{ret}, \alpha^R) \}$$

### My Derivation & Proof Scratchpad
```markdown
[Write your separating conjunction invariant and spatial frame rule application here]
```

---

## Exercise 5 (Level 4 — Synthesis: Nelson-Oppen Combination of EUF and Linear Real Arithmetic)
*Topic: Convex Theory Combination & Equality Sharing*

### Problem Statement
Consider the quantifier-free formula $\phi = (f(x) - f(y) > 0) \land (x + y \le 0) \land (x - y \ge 0) \land (y \ge 0)$.
1. Purify $\phi$ into separate signatures $\Sigma_1 = \{f\}$ (EUF) and $\Sigma_2 = \{0, +, -, \le\}$ (LRA).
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
1. Prove using Kripke semantics or normal forms that Double Negation Elimination $\neg \neg A \to A$ is not inhabitable.
2. Formulate Gödel's double-negation translation and explain its connection to Continuation-Passing Style (CPS) in functional programming.

### My Derivation & Proof Scratchpad
```markdown
[Write your non-inhabitation argument and CPS term translation here]
```
