# Formal Verification and Program Logics — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/06-formal-verification-and-program-logics`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: DPLL Boolean Satisfiability & Unit Propagation Trace
- **Tier 1 (Conceptual Clue)**: Look for clauses containing only a single unassigned literal (unit clauses). A unit clause forces that literal to True immediately.
- **Tier 2 (Structural / Decomposition Clue)**: Clause $C_5 = (\neg x_4)$ forces $x_4 = \text{False}$. Then clause $C_4 = (\neg x_3 \lor x_4)$ becomes $(\neg x_3 \lor \text{False}) = (\neg x_3)$, forcing $x_3 = \text{False}$.
- **Tier 3 (Algorithmic / Analytical Clue)**: With $x_3 = \text{False}$, $C_2 = (\neg x_1 \lor x_3)$ forces $\neg x_1 = \text{True} \implies x_1 = \text{False}$. Then $C_1 = (x_1 \lor x_2)$ forces $x_2 = \text{True}$. Finally, evaluate $C_3 = (\neg x_2 \lor \neg x_3) = (\text{False} \lor \text{True}) = \text{True}$. All clauses are satisfied: assignment is $(x_1=0, x_2=1, x_3=0, x_4=0)$.

---

## Hints for Exercise 2: Conflict-Driven Clause Learning (CDCL) & 1-UIP
- **Tier 1 (Conceptual Clue)**: In the implication graph, a conflict occurs when both $x$ and $\neg x$ are derived at the current decision level $d$.
- **Tier 2 (Structural / Decomposition Clue)**: The 1-UIP is the node at decision level $d$ through which all paths from the decision literal to the conflict node must pass, closest to the conflict.
- **Tier 3 (Algorithmic / Analytical Clue)**: Resolve the conflict clause with the antecedent clause of the most recently assigned literal on the trail. Repeat resolution until the resolvent contains exactly one literal from decision level $d$. That literal is the negation of the 1-UIP.

---

## Hints for Exercise 3: SMT Difference Logic (QF_IDL) via Negative Cycle Detection
- **Tier 1 (Conceptual Clue)**: Rewrite each constraint $x_i - x_j \le c$ as a directed edge $x_j \to x_i$ with weight $c$ (the triangle inequality $d(x_i) \le d(x_j) + c$).
- **Tier 2 (Structural / Decomposition Clue)**: A cycle $x_1 \xrightarrow{c_1} x_2 \xrightarrow{c_2} \dots \xrightarrow{c_k} x_1$ sums to $\sum_i (x_{i+1} - x_i) \le \sum_i c_i \implies 0 \le \sum c_i$. If $\sum c_i < 0$, we have $0 \le \text{negative number}$, an impossible contradiction.
- **Tier 3 (Algorithmic / Analytical Clue)**: Use the Bellman-Ford algorithm from a dummy source node $s$ with edge weight 0 to all vertices. If Bellman-Ford terminates in $n$ iterations without relaxing any edge on pass $n+1$, the shortest path distances $d(s, v)$ form a feasible potential.

---

## Hints for Exercise 4: Abstract Interpretation with Interval Domain & Widening
- **Tier 1 (Conceptual Clue)**: In a loop that increments a variable, iterative fixpoint calculation $[0, 0] \to [0, 1] \to [0, 2] \dots$ would take 100 steps to terminate. Widening immediately jumps an unstable bound to $+\infty$.
- **Tier 2 (Structural / Decomposition Clue)**: At loop head: iterate $X_0 = [0, 0]$. After one loop body: $X_1 = [0, 1]$. Widening $X_0 \nabla (X_0 \sqcup X_1) = [0, 0] \nabla [0, 1] = [0, +\infty)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Apply the loop condition $x < 100$: intersect $[0, +\infty) \sqcap [-\infty, 99] = [0, 99]$. After the body $x + 1$, we get $[1, 100]$. Narrowing intersects the widened post-fixpoint with the loop transfer function, stabilizing at $[0, 100]$.

---

## Hints for Exercise 5: Symbolic Model Checking with BDDs & CTL
- **Tier 1 (Conceptual Clue)**: In CTL, $\mathbf{EX} \phi$ means "there exists a successor satisfying $\phi$". The backward step is computed symbolically by relational product $\text{Pre}_\exists(S) = \exists s'. (T(s, s') \land S(s'))$.
- **Tier 2 (Structural / Decomposition Clue)**: $\mathbf{EF} \phi$ is the least fixed point: $Z_0 = \emptyset, Z_{k+1} = \phi \lor \text{Pre}_\exists(Z_k)$. $\mathbf{AG} \phi$ is the greatest fixed point: $Z_0 = S, Z_{k+1} = \phi \land \text{Pre}_\forall(Z_k)$.
- **Tier 3 (Algorithmic / Analytical Clue)**: In a finite boolean state space of $n$ bits, the lattice of state subsets has height $2^n$. Because the transformers are monotone, by Tarski's Theorem the sequence $Z_k$ must stabilize in at most $2^n$ iterations.

---

## Hints for Exercise 6: Separation Logic & The Frame Rule
- **Tier 1 (Conceptual Clue)**: The spatial conjunction $P * Q$ asserts that the heap can be split into two disjoint parts $h_1$ and $h_2$ ($h_1 \cap h_2 = \emptyset$) where $h_1 \models P$ and $h_2 \models Q$.
- **Tier 2 (Structural / Decomposition Clue)**: The Frame Rule states that if command $C$ executes correctly on a local footprint $P$ producing $Q$, it will also execute correctly on a larger heap $P * R$, leaving the untouched frame $R$ completely unaffected.
- **Tier 3 (Algorithmic / Analytical Clue)**: For linked list reversal, the loop invariant maintains two disjoint lists: $i$ pointing to the unreversed suffix $\alpha_2$, and $j$ pointing to the reversed prefix $\text{rev}(\alpha_1)$. The loop body transfers the head cell from $i$ to $j$ using small footprint pointer updates.

---

## Hints for Exercise 7: Decidability Frontiers of Separation Logic
- **Tier 1 (Conceptual Clue)**: Why does arithmetic break decidability? Integers allow encoding arbitrary tape cells, and separating conjunction allows encoding pointers between configurations.
- **Tier 2 (Structural / Decomposition Clue)**: A Two-Counter Minsky Machine can be encoded by representing counter values $c_1, c_2$ as lengths of linked lists or arithmetic constraints $x = c_1, y = c_2$.
- **Tier 3 (Algorithmic / Analytical Clue)**: The decidable fragment of Berdine et al. restricts formulas to pure equalities/disequalities and non-recursive points-to and list-segment predicates $\text{ls}(x, y)$ without arithmetic.
