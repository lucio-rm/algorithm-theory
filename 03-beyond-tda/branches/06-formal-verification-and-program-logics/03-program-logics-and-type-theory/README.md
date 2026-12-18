# Sub-Branch 06.3 — Program Logics and Type Theory

> **Parent Branch**: [Formal Verification and Program Logics](../README.md)  
> **Companion Module**: [`formal_verification.py`](../formal_verification.py) (`SeparationLogicHeap`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Automated tools like SAT solvers and Interval analyzers work wonders for simple safety checks, yet verifying that a sorting routine actually returns a sorted permutation—or that a C pointer-manipulation routine never corrupts an unrelated linked list—requires **deductive program logics**.

**Hoare Logic** reasons mathematically about imperative state via `{Precondition} Code {Postcondition}` triples and loop invariants. When programs mutate dynamic heap pointers, classical Hoare logic suffers from *aliasing nightmares* (modifying `*p` might secretly change `*q`). **Separation Logic** fixes aliasing locally via the **separating conjunction $P * Q$** (meaning $P$ and $Q$ own *disjoint* pieces of memory!), allowing a local proof on two nodes to scale untouched to an entire operating system via the **Frame Rule**. Meanwhile, **Type Theory & Curry–Howard** reveal that writing a well-typed functional program *is* literally writing a constructive mathematical proof!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $\{P\} \, C \, \{Q\}$ | Hoare triple: if state $\sigma \models P$ before $C$ and $C$ terminates in $\sigma'$, then $\sigma' \models Q$ (partial correctness). |
| $\operatorname{wp}(C, Q)$ | Dijkstra's weakest precondition: weakest predicate $P$ ensuring $C$ terminates cleanly in $Q$. |
| $h : \text{Loc} \rightharpoonup \text{Val}$ | Finite partial function representing a heaplet of allocated memory addresses. |
| $h_1 \perp h_2,\, h_1 \cdot h_2$ | Disjoint heap domains ($\operatorname{dom}(h_1) \cap \operatorname{dom}(h_2) = \emptyset$) and their disjoint union. |
| $(P * Q)(h)$ | Separating conjunction: $\exists h_1 \perp h_2$ such that $h = h_1 \cdot h_2$, $h_1 \models P$, and $h_2 \models Q$. |
| $P \mathbin{-\!\!*} Q$ | Separating implication (magic wand): adding any disjoint heap $h' \models P$ yields $h \cdot h' \models Q$. |
| $\Pi (x : A), B(x)$ | Dependent product type ($\forall x \in A, B(x)$ under Curry–Howard). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Hoare While-Rule & Weakest Precondition Soundness
**Theorem 3.1 (Soundness of Hoare Loop Rule).** *If $\{I \land b\} \, C \, \{I\}$ holds for every single iteration of body $C$, then $\{I\} \, \mathbf{while}\; b \; \mathbf{do}\; C \, \{I \land \neg b\}$ holds for partial correctness (and total correctness if a well-founded variant $V \in \mathbb{Z}_{\ge 0}$ strictly decreases each iteration).*

*Proof.*
1. Suppose initial state $\sigma_0 \models I$, and suppose the loop terminates after $k \ge 0$ iterations through states $\sigma_0 \to \sigma_1 \to \dots \to \sigma_k$.
2. By induction on $j = 0, \dots, k$: base case $\sigma_0 \models I$ holds by hypothesis. For $j < k$, the loop did not exit at $\sigma_j$, so $\sigma_j \models b$, hence $\sigma_j \models I \land b$. By the premise $\{I \land b\} \, C \, \{I\}$, executing $C$ produces $\sigma_{j+1} \models I$.
3. Upon termination at step $k$, the guard must be False ($\sigma_k \models \neg b$), and by step 2 $\sigma_k \models I$, so $\sigma_k \models I \land \neg b$. (If additionally a natural-number ranking function $V(\sigma) \in \mathbb{N}$ satisfies $V(\sigma_{j+1}) < V(\sigma_j)$ whenever $\sigma_j \models I \land b$, well-foundedness of $\mathbb{N}$ forbids $k = \infty$, proving total termination!) $\blacksquare$

### B. Separation Logic Frame Rule (O'Hearn, Reynolds & Yang, 2001)
$$\frac{\{P\} \, C \, \{Q\}}{\{P * R\} \, C \, \{Q * R\}} \quad \big(\text{provided } \operatorname{Mod}(C) \cap \operatorname{FV}(R) = \emptyset\big)$$

*Why Frame Soundness Requires Tight Footprint Semantics ("Fault-Avoiding" Triples).*
In Separation Logic, $\{P\} \, C \, \{Q\}$ means: if started in heap $h \models P$, $C$ **never faults** (never dereferences an unallocated address outside $\operatorname{dom}(h)$!), and if it terminates, produces $h' \models Q$.
- Now start in a larger heap $h_{\text{big}} = h_P \cdot h_R$ with $h_P \models P$ and $h_R \models R$ ($h_P \perp h_R$).
- By **Safety Monotonicity** and the **Frame Property**: because $C$ already runs fault-free on the tiny sub-heap $h_P$ alone, $C$ can never read or write any address in $h_R$ (had $C$ touched an address outside $h_P$, it would have faulted on $h_P$)! And since $\operatorname{Mod}(C) \cap \operatorname{FV}(R) = \emptyset$, no stack variable mentioned in $R$ changes either.
- Therefore $h_R$ stays completely untouched ($h_R \models R$) while $h_P$ transforms into $h_Q \models Q$ disjoint from $h_R$, giving $h_{\text{big}}' = h_Q \cdot h_R \models Q * R$! $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Hoare Logic + `wp` Verification Trace (Multiplication by Repeated Addition)**:
   Prove $\{n \ge 0\} \; \texttt{s := 0; i := 0; while (i < n) do (s := s + a; i := i + 1)} \; \{s = n \cdot a\}$:
   - Choose invariant $I \equiv (s = i \cdot a \land 0 \le i \le n)$ and variant $V = n - i$.
   - *Initialization*: $\operatorname{wp}(\texttt{s := 0; i := 0}, I) = (0 = 0 \cdot a \land 0 \le 0 \le n) \equiv (0 \le n)$, implied by precondition $n \ge 0$!
   - *Maintenance*: $\operatorname{wp}(\texttt{s := s + a; i := i + 1}, I) = \big(s + a = (i + 1) \cdot a \land 0 \le i + 1 \le n\big)$.
     Assuming $I \land (i < n)$: $s + a = i \cdot a + a = (i + 1) \cdot a$, and $0 \le i < n \implies 1 \le i + 1 \le n$ (and $V' = n - (i+1) < n - i = V$, $V \ge 0$). Holds!
   - *Postcondition*: $I \land \neg(i < n) \implies (0 \le i \le n \land i \ge n) \implies i = n \implies s = n \cdot a$. $\blacksquare$
2. **Separation Logic Anti-Aliasing Trace**:
   Consider `{x |-> 3 * y |-> 5}  [x] := 9  {x |-> 9 * y |-> 5}`:
   - Local mutation axiom gives `{x |-> 3} [x] := 9 {x |-> 9}`.
   - Apply the **Frame Rule** with $R \equiv (y \mapsto 5)$ (modifying neither `y` nor `[y]`): we immediately conclude `{x |-> 3 * y |-> 5} [x] := 9 {x |-> 9 * y |-> 5}`!
   - Notice why $*$ is crucial: had we written classical conjunction $x \mapsto 3 \land y \mapsto 5$, we could **not** rule out $x = y$ without explicit $x \neq y$ boilerplate (for $O(n)$ pointers, avoiding $\binom{n}{2}$ non-aliasing formulas)!

---

## 5. Complexity Comparison Table

| Formalism | Reasoning Scope | Automation / Proof Effort | Industrial Ecosystem |
| :--- | :--- | :--- | :--- |
| **Hoare Logic / WP (VCGen)** | Imperative functional correctness | Automated via Z3/CVC5 + user invariants | Dafny, Why3, Frama-C |
| **Separation Logic** | Pointer / heap aliasing & concurrency | Local footprints; automated bi-abduction | Meta Infer, RustBelt, Iris (Coq) |
| **Dependent Type Theory (CIC / Lean)** | Full mathematics + certified compilers | Interactive proof assistants + tactics | Coq (CompCert), Lean 4 (Mathlib) |
| **Linear / Affine Types** | Resource ownership & memory safety | Compile-time linear/borrow checking | Rust borrow checker |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Weak Loop Invariant Failure**: If you pick $I \equiv (s = i \cdot a)$ without $0 \le i \le n$, initialization and maintenance pass—yet at loop exit $I \land (i \ge n)$ allows $i > n$ (if started with $i > n$) or fails to prove $i = n$! Similarly, missing a variant $V \ge 0$ only proves *partial* correctness (an infinite loop vacuously satisfies $\{P\} \texttt{while true do skip} \{Q\}$!).
2. **Violating the Frame Condition**: Applying the Frame Rule to $R \equiv (z = x)$ across `x := x + 1` is unsound because `x` $\in \operatorname{Mod}(C) \cap \operatorname{FV}(R)$!
3. **Python Implementation Walkthrough ([`formal_verification.py`](../formal_verification.py))**:
   - `SeparationLogicHeap`: Implements disjoint heaplets $h_1 \perp h_2$, separating conjunction $*$ evaluation, and safe pointer mutation checks.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`mathematical-foundations`](../../../../00-prerequisites/mathematical-foundations/README.md) | [`godel-incompleteness-and-model-theory`](../../14-computability-theory-and-mathematical-logic/03-godel-incompleteness-and-model-theory/README.md).
- **Verified References**: Reynolds (2002, *LICS* — Separation Logic); Pierce et al. (*Software Foundations*); Leroy (2009, *Commun. ACM* — CompCert).
- **Mastery Check**:
  - [ ] Prove soundness of Hoare's While-Rule by induction on loop iterations and well-foundedness for total correctness.
  - [ ] Compute $\operatorname{wp}(C, Q)$ for an iterative loop and prove all 3 verification conditions (init, step, exit).
  - [ ] Explain why Separation Logic's $*$ eliminates $O(n^2)$ aliasing inequalities and why fault-avoidance is required for Frame Rule soundness.
  - [ ] Explain the Curry–Howard correspondence between types/programs and propositions/proofs.
