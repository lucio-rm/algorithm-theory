# Sub-Branch 06.1 — SAT, SMT and Decision Procedures

> **Parent Branch**: [Formal Verification and Program Logics](../README.md)  
> **Companion Module**: [`formal_verification.py`](../formal_verification.py) (`CDCLSatSolver`, `DifferenceLogicTheorySolver`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Even though Boolean Satisfiability (SAT) is $\mathbf{NP}$-complete in the worst case, modern **CDCL (Conflict-Driven Clause Learning)** SAT solvers routinely solve industrial formulas with millions of variables in seconds! Why? Instead of blindly backtracking like naive DPLL, CDCL watches *why* a partial assignment hit a contradiction, extracts the **First Unique Implication Point (1-UIP)** cut from its implication graph, learns a compact new clause preventing that dead-end forever, and backjumps directly over irrelevant decisions!

**SMT (Satisfiability Modulo Theories)** lifts CDCL from pure Booleans to rich mathematical theories—uninterpreted functions ($f(x) = f(y)$), difference constraints ($x_i - x_j \le c_{ij}$), linear arithmetic, and bitvectors—by tightly coupling a SAT skeleton with specialized polynomial-time theory solvers ($\text{DPLL}(T)$).

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $F = C_1 \land \dots \land C_m$ | CNF formula over variables $x_1, \dots, x_n$; literals $\ell \in \{x_i, \neg x_i\}$. |
| $G_{\text{imp}} = (V, E)$ | Implication DAG recording decision literals (in-degree $0$), unit-propagated literals, and conflict node $\kappa$. |
| $d(\ell) \in \mathbb{Z}_{\ge 0}$ | Decision level at which literal $\ell$ was assigned ($0$ = top-level unit propagation). |
| $\text{1-UIP}$ | First Unique Implication Point: node in $G_{\text{imp}}$ closest to $\kappa$ that dominates all paths from the current decision literal to $\kappa$. |
| $\mathcal{T}$ | First-order background theory ($\text{EUF}$, $\text{IDL}/\text{RDL}$, $\text{LRA}$, $\text{BV}$). |
| $x_i - x_j \le c_{ij}$ | Difference logic constraint corresponding to directed edge $x_j \xrightarrow{c_{ij}} x_i$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. 1-UIP Conflict Resolution Correctness & Backjumping
When Boolean Constraint Propagation (BCP) reaches a conflicting clause $C_{\text{conf}}$ at decision level $d > 0$:
1. Every literal $\ell \in C_{\text{conf}}$ is currently False (so $\neg \ell$ appears in $G_{\text{imp}}$ at some level $\le d$).
2. Maintain working conflict clause $C \leftarrow C_{\text{conf}}$. While $C$ contains **more than one** literal assigned at the current decision level $d$:
   - Pick the *most recently assigned* literal $\neg p \in C$ at level $d$ (reverse assignment order on trail!), whose antecedent clause is $A(p) = (p \lor \neg q_1 \lor \dots \lor \neg q_r)$.
   - Replace $C \leftarrow \text{Resolve}(C, A(p), p)$.
3. **Theorem 3.1 (Asserting Clause Guarantee — Marques-Silva & Sakallah, 1999).** *This backward resolution loop terminates at a unique clause $C_{\text{1-UIP}}$ containing **exactly one** literal $\ell^*$ at decision level $d$, and all other literals at levels $< d$.*

*Proof.*
- Because the trail at level $d$ is a finite ordered DAG rooted at the single decision literal $x_{\text{dec}}@d$, every path from $x_{\text{dec}}@d$ to the conflict passes through the 1-UIP node $u^*$ (which exists because $x_{\text{dec}}@d$ itself dominates $\kappa$!).
- Resolving the latest level-$d$ literal on the trail *never* steps past $u^*$, and once the clause contains only $\neg u^*$ at level $d$ (and literals from levels $< d$), the loop halts!
- Because $C_{\text{1-UIP}}$ is a Resolution consequence of $F$, $F \models C_{\text{1-UIP}}$ (soundness). Backjumping to the *second-highest* decision level $d_{\text{back}} = \max(\{0\} \cup \{d(\ell) : \ell \in C_{\text{1-UIP}} \setminus \{\ell^*\}\})$ immediately turns $C_{\text{1-UIP}}$ into a **unit clause** forcing $\ell^*$ to True! $\blacksquare$

### B. Difference Logic via Negative Cycles & Nelson–Oppen Combination
1. **Difference Logic ($\text{IDL}/\text{RDL}$)**: A conjunction $\bigwedge_{(i,j)} (x_i - x_j \le c_{ij})$ is satisfiable over $\mathbb{R}$ (and over $\mathbb{Z}$ when $c_{ij} \in \mathbb{Z}$) **if and only if** the weighted directed graph with edges $x_j \xrightarrow{c_{ij}} x_i$ contains **no negative-weight directed cycle**.
   *Proof*: If a cycle $x_{i_1} \to \dots \to x_{i_k} \to x_{i_1}$ has negative weight $< 0$, summing $x_{i_{r+1}} - x_{i_r} \le c$ around the cycle yields $0 \le \sum c < 0$ (unsatisfiable). Conversely, with no negative cycle, adding source $s \xrightarrow{0} x_i$ makes Bellman–Ford shortest paths $d(x_i)$ satisfy $d(x_i) \le d(x_j) + c_{ij} \iff d(x_i) - d(x_j) \le c_{ij}$!
2. **Nelson–Oppen Theory Combination**: Two signature-disjoint, **stably infinite** theories $\mathcal{T}_1, \mathcal{T}_2$ (every satisfiable formula has an infinite model) share variables $V_{\text{shared}}$; purifying mixed terms (`f(x + 1) = y` $\mapsto$ `v = x + 1, f(v) = y`) and propagating all entailed variable equalities $x = y$ (or arrangement disjunctions in non-convex theories) is sound and complete!

---

## 4. Worked Numerical Trace

1. **CDCL 1-UIP Conflict Analysis Trace**:
   Suppose level-1 decision $x_1 = \text{True}$ triggers unit propagation across:
   $C_1 = (\neg x_1 \lor x_2)$, $C_2 = (\neg x_1 \lor x_3)$, $C_3 = (\neg x_2 \lor \neg x_3 \lor x_4)$, $C_4 = (\neg x_2 \lor \neg x_4)$.
   - Trail at level 1: `x1=T (dec)` $\to$ `x2=T (from C1)` $\to$ `x3=T (from C2)` $\to$ `x4=T (from C3)` $\to$ **Conflict on $C_4$**!
   - Backward resolution starting at $C = C_4 = (\neg x_2 \lor \neg x_4)$ (both at level 1; latest on trail is $x_4$ with antecedent $C_3$):
     1. $\text{Resolve}((\neg x_2 \lor \neg x_4), (\neg x_2 \lor \neg x_3 \lor x_4), x_4) = (\neg x_2 \lor \neg x_3)$ (still $2$ literals at level 1!).
     2. Latest on trail in $\{\neg x_2, \neg x_3\}$ is $x_3$ (antecedent $C_2 = (\neg x_1 \lor x_3)$):
        $\text{Resolve}((\neg x_2 \lor \neg x_3), (\neg x_1 \lor x_3), x_3) = (\neg x_1 \lor \neg x_2)$.
     3. Latest is $x_2$ (antecedent $C_1 = (\neg x_1 \lor x_2)$):
        $\text{Resolve}((\neg x_1 \lor \neg x_2), (\neg x_1 \lor x_2), x_2) = (\neg x_1)$!
   - Result: **Learned unit clause $(\neg x_1)$**, backjump to level $0$, and permanently assert $x_1 = \text{False}$!
2. **Difference Logic Negative Cycle Check**:
   Constraints: $x_1 - x_2 \le 3$, $x_2 - x_3 \le -5$, $x_3 - x_1 \le 1$.
   Directed cycle $x_2 \xrightarrow{3} x_1 \xrightarrow{1} x_3 \xrightarrow{-5} x_2$ has total weight $3 + 1 - 5 = -1 < 0 \implies$ **UNSAT**, and the negative cycle itself forms the minimal **theory lemma** $\neg(x_1 - x_2 \le 3 \land x_2 - x_3 \le -5 \land x_3 - x_1 \le 1)$ sent back to the SAT engine!

---

## 5. Complexity Comparison Table

| Solver Engine / Theory | Decision Complexity | Core Algorithm | Role in Verification |
| :--- | :--- | :--- | :--- |
| **CDCL SAT** | $\mathbf{NP}$-complete | 2-Watched Literals + 1-UIP + VSIDS | Hardware equivalence, bounded model checking |
| **EUF (Uninterpreted Functions)** | $O(m \alpha(n))$ ($\mathbf{P}$) | Union-Find Congruence Closure | Compiler optimization & datapath equivalence |
| **Difference Logic (IDL / RDL)** | $O(V E)$ ($\mathbf{P}$) | Bellman–Ford + Negative-Cycle Conflict | Timing analysis, array bounds, scheduling |
| **Linear Real Arithmetic (LRA)** | $\mathbf{P}$ (Simplex practical) | Dual Simplex + Farkas Conflict Lemmas | Cyber-physical systems, invariant synthesis |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Missing Stably-Infinite Assumption in Nelson–Oppen**: Combining a finite-domain theory (e.g., 2-bit integers $\{0, 1, 2, 3\}$) with an infinite theory using naive equality propagation fails soundness when finite cardinality constraints clash (`x != y` for 5 distinct variables in 2-bit arithmetic)!
2. **2-Watched-Literal Invariant Violation**: In CDCL, failing to update a watched literal when it becomes False without finding a non-False replacement misses unit propagations silently; conversely, on backtracking, watched pointers require *zero* unrolling!
3. **Python Implementation Walkthrough ([`formal_verification.py`](../formal_verification.py))**:
   - `CDCLSatSolver`: Implements unit propagation, conflict resolution clause learning, and non-chronological backjumping.
   - `DifferenceLogicTheorySolver`: Implements Bellman–Ford feasibility checking and minimal negative-cycle conflict extraction.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`propositional-proof-complexity`](../../10-proof-complexity-and-verifiable-computation/01-propositional-proof-complexity/README.md) | [`abstract-interpretation-and-model-checking`](../02-abstract-interpretation-and-model-checking/README.md).
- **Verified References**: Marques-Silva & Sakallah (1999, *IEEE Trans. Comput.* — GRASP 1-UIP); Nieuwenhuis, Oliveras & Tinelli (2006, *J. ACM* — DPLL(T)); Biere et al. (2021, *Handbook of Satisfiability*).
- **Mastery Check**:
  - [ ] Prove why 1-UIP backward resolution always terminates in a clause with exactly one literal at the current decision level.
  - [ ] Explain why 2-Watched Literals require no pointer restoration during backtracking.
  - [ ] Prove that Difference Logic satisfiability is equivalent to absence of negative-weight cycles and extract a theory conflict lemma.
  - [ ] Explain the role of purification and stably-infinite theories in Nelson–Oppen combination.
