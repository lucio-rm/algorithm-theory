# Sub-Branch 06.2 — Abstract Interpretation and Model Checking

> **Parent Branch**: [Formal Verification and Program Logics](../README.md)  
> **Companion Module**: [`formal_verification.py`](../formal_verification.py) (`Interval`, `IntervalAbstractInterpreter`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

By Rice's Theorem, no algorithm can decide every semantic bug (like *"Can this pointer ever dereference NULL?"*) with $100\%$ precision for arbitrary programs. **Abstract Interpretation** (Cousot & Cousot, 1977) escapes undecidability by trading exactness for **sound one-sided approximation**: it executes the program over coarse mathematical shapes—such as intervals $[l, u]$ or octagons—guaranteeing that every real runtime state is covered inside the computed abstract envelope (**zero false negatives**).

Meanwhile, **Model Checking** explores finite-state or symbolic transition systems against temporal logic specifications ($\square P$: *"always safe"*, $\lozenge P$: *"eventually responds"*), using **IC3 / Property Directed Reachability (PDR)** to synthesize inductive safety invariants without unrolling exponentially long execution traces.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $(C, \sqsubseteq_C),\, (A, \sqsubseteq_A)$ | Concrete domain (e.g., $2^{\mathbb{Z}^k}$) and abstract complete lattice (e.g., Intervals $\mathcal{I}$). |
| $\alpha : C \to A,\, \gamma : A \to C$ | **Galois connection**: $\alpha(c) \sqsubseteq_A a \iff c \sqsubseteq_C \gamma(a)$ ($\alpha$: abstraction, $\gamma$: concretization). |
| $F^\sharp : A \to A$ | Sound abstract transformer satisfying $F(\gamma(a)) \sqsubseteq_C \gamma(F^\sharp(a))$ for concrete step $F$. |
| $\nabla : A \times A \to A$ | **Widening operator** forcing finite termination on infinite ascending chains in $A$. |
| $\Delta : A \times A \to A$ | **Narrowing operator** tightening overapproximations post-fixpoint ($\sqsubseteq$ descending chain). |
| $\square \phi,\, \lozenge \phi,\, \phi \mathcal{U} \psi$ | LTL temporal modalities: Globally, Eventually, and Until over infinite traces $\pi \in \Sigma^\omega$. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Soundness of Abstract Interpretation via Knaster–Tarski & Widening
**Theorem 3.1 (Cousot & Cousot, *POPL* 1977).** *Let $(\alpha, \gamma)$ be a Galois connection between complete lattices $C$ and $A$, and let $F^\sharp$ be a sound monotone abstract transformer for $F$. Then:*
1. *(Soundness of Least Fixpoint)*: $\operatorname{lfp}(F) \sqsubseteq_C \gamma(\operatorname{lfp}(F^\sharp))$.
2. *(Widening Convergence)*: For any widening operator $\nabla$ satisfying (i) $x \sqcup y \sqsubseteq_A x \nabla y$ and (ii) for every ascending sequence $y_0 \sqsubseteq y_1 \sqsubseteq \dots$, the sequence $x_0 = y_0, \; x_{k+1} = x_k \nabla y_{k+1}$ stabilizes in finitely many steps, iterating $x_{k+1} = x_k \nabla F^\sharp(x_k)$ yields a **post-fixpoint** $x^*$ in finite steps satisfying $\operatorname{lfp}(F) \sqsubseteq_C \gamma(x^*)$!

*Proof (Step-by-Step).*
1. By Knaster–Tarski's Fixpoint Theorem, $\operatorname{lfp}(F^\sharp) = \bigsqcap \{ a \in A : F^\sharp(a) \sqsubseteq_A a \}$ (and similarly for $\operatorname{lfp}(F)$). Let $a^* \in A$ be *any* abstract post-fixpoint ($F^\sharp(a^*) \sqsubseteq_A a^*$).
2. By soundness of $F^\sharp$ and monotonicity of $\gamma$:
   $$F(\gamma(a^*)) \sqsubseteq_C \gamma(F^\sharp(a^*)) \sqsubseteq_C \gamma(a^*).$$
   Thus $\gamma(a^*)$ is a concrete post-fixpoint of $F$, which by Knaster–Tarski implies $\operatorname{lfp}(F) \sqsubseteq_C \gamma(a^*)$!
3. Under widening, $x_k \sqsubseteq_A x_k \sqcup F^\sharp(x_k) \sqsubseteq_A x_k \nabla F^\sharp(x_k) = x_{k+1}$ forms an ascending chain that stabilizes at some finite index $m$ with $x_{m+1} = x_m$. Hence $F^\sharp(x_m) \sqsubseteq_A x_m \nabla F^\sharp(x_m) = x_{m+1} = x_m$, meaning $x_m$ is a valid post-fixpoint of $F^\sharp$, so $\operatorname{lfp}(F) \sqsubseteq_C \gamma(x_m)$! $\blacksquare$

### B. IC3 / Property Directed Reachability (Bradley, 2011)
Given transition system $(I, T)$ and safety property $P$, IC3 maintains a monotone chain of overapproximating state formulas $F_0 = I, F_1, \dots, F_k$ satisfying:
1. $F_i \implies P$ (every frame proves safety),
2. $F_i \implies F_{i+1}$ (monotone chain),
3. $F_i \land T \implies F_{i+1}'$ (step-image containment).
When a bad state $s \models \neg P$ is reachable backward from $F_k$, IC3 recursively blocks predecessors using SAT queries (`F_j ∧ T ∧ ¬s ∧ s'`) to learn inductive clauses pushed forward—halting with a global inductive invariant the instant $F_i = F_{i+1}$ for some $i < k$, or returning a concrete counterexample trace!

---

## 4. Worked Numerical Trace

Trace **Interval Abstract Interpretation with Widening + Narrowing** on the loop:
```
x := 0;
while (x < 10) do x := x + 1;
```
Abstract domain $\mathcal{I}$ of intervals $[a, b]$ ($a \le b$, plus $\bot$); standard widening:
$$[a, b] \nabla [c, d] = \big[ (\text{if } c < a \text{ then } -\infty \text{ else } a), \;\; (\text{if } d > b \text{ then } +\infty \text{ else } b) \big].$$
1. **Ascending Iteration with Widening**:
   - Init before loop header: $x_0 = [0, 0]$.
   - Iteration 1: loop body guard `x < 10` restricts $[0, 0] \cap (-\infty, 9] = [0, 0]$, increment gives $[1, 1]$. Join $y_1 = [0, 0] \sqcup [1, 1] = [0, 1]$.
     Apply widening: $x_1 = [0, 0] \nabla [0, 1] = [0, +\infty)$! (Because upper bound grew $1 > 0$, $\nabla$ jumps to $+\infty$!)
   - Iteration 2: guard `x < 10` gives $[0, +\infty) \cap (-\infty, 9] = [0, 9]$, increment gives $[1, 10]$. Join with $x_0$: $[0, 0] \sqcup [1, 10] = [0, 10] \sqsubseteq [0, +\infty)$, so $x_2 = [0, +\infty) \nabla [0, 10] = [0, +\infty)$ (**stabilized!**).
   - Post-fixpoint check after loop exit (`x >= 10`): $[0, +\infty) \cap [10, +\infty) = [10, +\infty)$ (sound, yet loses upper bound $10$!).
2. **Descending Narrowing Step ($\Delta$)**:
   Define $[a, b] \Delta [c, d]$ replacing $\pm\infty$ bounds with finite ones ($c$ if $a = -\infty$, $d$ if $b = +\infty$):
   - Re-evaluate loop header from $x_2 = [0, +\infty)$: $F^\sharp([0, +\infty)) = [0, 0] \sqcup (([0, +\infty) \cap (-\infty, 9]) + 1) = [0, 0] \sqcup [1, 10] = [0, 10]$.
   - Narrowing: $x_3 = [0, +\infty) \Delta [0, 10] = \mathbf{[0, 10]}$!
   - Loop exit (`x >= 10`): $[0, 10] \cap [10, +\infty) = \mathbf{[10, 10]}$ — recovering the **exact** postcondition $x = 10$ in 1 narrowing step!

---

## 5. Complexity Comparison Table

| Verification Technique | Domain / Logic | Precision vs. Scalability | Key Theorem / Tool |
| :--- | :--- | :--- | :--- |
| **Interval Domain ($\mathcal{I}$)** | Non-relational boxes $[l_i, u_i]$ | $O(n)$ per step; misses $x = y$ | Cousot–Cousot (1977); Astrée |
| **Octagon / Polyhedra Domain** | $\pm x_i \pm x_j \le c$ / $Ax \le b$ | $O(n^3)$ / exponential | Captures relational bounds (`i <= n`) |
| **Automata LTL Model Checking** | $\mathcal{M} \times \mathcal{B}_{\neg \varphi}$ | $O(\lvert \mathcal{M} \rvert \cdot 2^{\lvert \varphi \rvert})$ | Büchi emptiness (lasso cycle check) |
| **IC3 / PDR** | SAT-backed relative induction | Polynomial per frame; scales to $10^5$ latches | Bradley (2011) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Relational Blindness in Interval Domains**: On `x := 0; y := 0; while (x < 10) { x := x + 1; y := y + 1; }`, Intervals prove $x \in [0, 10], y \in [0, 10]$, yet **cannot** prove the invariant $x - y = 0$ (e.g., failing to verify `assert(x == y)`), requiring Octagon or Polyhedral domains.
2. **Unsound Non-Monotone Widening**: Applying widening *only* at arbitrary steps or forgetting the initial entry state $[0, 0]$ during narrowing can drop below $\operatorname{lfp}(F)$, breaking soundness!
3. **Python Implementation Walkthrough ([`formal_verification.py`](../formal_verification.py))**:
   - `Interval`, `IntervalAbstractInterpreter`: Implements abstract arithmetic (`+`, `-`, `*`), join $\sqcup$, widening $\nabla$, narrowing $\Delta$, and loop fixpoint iteration.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`sat-smt-and-decision-procedures`](../01-sat-smt-and-decision-procedures/README.md) | [`godel-incompleteness-and-model-theory`](../../14-computability-theory-and-mathematical-logic/03-godel-incompleteness-and-model-theory/README.md).
- **Verified References**: Cousot & Cousot (1977, *POPL*); Bradley (2011, *VMCAI* — IC3); Baier & Katoen (2008, *Principles of Model Checking*).
- **Mastery Check**:
  - [ ] Prove $\operatorname{lfp}(F) \sqsubseteq_C \gamma(\operatorname{lfp}(F^\sharp))$ and soundness of any widening post-fixpoint $x_m$.
  - [ ] Execute interval abstract interpretation with widening $\nabla$ and narrowing $\Delta$ on a bounded loop to recover exact exit bounds.
  - [ ] Construct an invariant where Intervals fail ($x = y$) and explain how Octagons resolve it.
  - [ ] Explain how IC3/PDR discovers inductive invariants without unrolling the transition relation $k$ times.
