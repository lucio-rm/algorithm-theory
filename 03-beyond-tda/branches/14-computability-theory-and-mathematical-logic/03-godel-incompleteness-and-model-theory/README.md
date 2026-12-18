# Sub-Branch 14.3 — Gödel Incompleteness and Model Theory

> **Parent Branch**: [Computability Theory and Mathematical Logic](../README.md)  
> **Companion Module**: [`computability_and_logic.py`](../computability_and_logic.py) (`BuchiAutomaton`, `ParityGame`, `type_check`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

In 1900, David Hilbert envisioned reducing all of mathematics to a finite, mechanical set of axioms and deduction rules that would be simultaneously **consistent** (never proving a contradiction) and **complete** (proving or disproving every mathematical statement). In 1931, Kurt Gödel proved this dream is structurally impossible: *any* consistent, effectively axiomatized formal system strong enough to express basic integer addition and multiplication (like Peano Arithmetic or ZFC) inevitably leaves true arithmetical sentences unprovable—and cannot even prove its own consistency!

Modern theoretical computer science bridges this foundational limit with reactive synthesis and type theory: **Büchi automata** and **Parity Games** decide infinite-horizon temporal specifications ($\omega$-regular properties), while the **Curry–Howard Isomorphism** identifies constructive proofs directly with well-typed programs!

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $T$ | Consistent, computably enumerable (c.e.) first-order theory extending Robinson Arithmetic $Q$ (or Peano Arithmetic $\text{PA}$). |
| $\ulcorner \varphi \urcorner \in \mathbb{N}$ | Gödel number (computable syntactic code) of formula $\varphi$. |
| $\text{Prov}_T(x)$ | Arithmetic $\Sigma_1^0$-formula expressing *"there exists a valid $T$-proof of formula with Gödel number $x$"*. |
| $\text{Con}(T)$ | Arithmetic consistency sentence $\neg \text{Prov}_T(\ulcorner 0 = 1 \urcorner)$. |
| $\mathcal{G} = (V_0 \sqcup V_1, E, p)$ | Two-player **Parity Game** with priorities $p : V \to \{1, \dots, c\}$; Player $0$ (Even) wins infinite play $\pi$ iff $\max \{p(v) : v \text{ appears infinitely often in } \pi\}$ is even. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Gödel's Diagonal Lemma & Incompleteness Theorems (1931)
**Lemma 3.1 (Diagonal / Fixed-Point Lemma).** *For any formula $\psi(x)$ with one free variable in the language of $\text{PA}$, there exists a sentence $\theta$ such that $\text{PA} \vdash \theta \leftrightarrow \psi(\ulcorner \theta \urcorner)$.*

*Proof.* Define the computable diagonalization function $\operatorname{diag}(n)$ that takes the Gödel number $n = \ulcorner \alpha(x) \urcorner$ of a formula with one free variable and returns $\ulcorner \alpha(\overline{n}) \urcorner$ (substituting the numeral $\overline{n}$ for $x$). Because $\operatorname{diag}$ is computable, it is representable by a formula in $\text{PA}$. Define $\beta(x) \triangleq \psi(\operatorname{diag}(x))$, let $m = \ulcorner \beta(x) \urcorner$, and set $\theta \triangleq \beta(\overline{m}) = \psi(\operatorname{diag}(\overline{m}))$. Since $\operatorname{diag}(m) = \ulcorner \beta(\overline{m}) \urcorner = \ulcorner \theta \urcorner$, $\text{PA} \vdash \operatorname{diag}(\overline{m}) = \overline{\ulcorner \theta \urcorner}$, whence $\text{PA} \vdash \theta \leftrightarrow \psi(\ulcorner \theta \urcorner)$! $\blacksquare$

**Theorem 3.2 (Gödel's First & Second Incompleteness Theorems, 1931).**
1. *First Theorem*: Applying Lemma 3.1 to $\psi(x) \equiv \neg \text{Prov}_T(x)$ yields $G_T$ satisfying $T \vdash G_T \leftrightarrow \neg \text{Prov}_T(\ulcorner G_T \urcorner)$.
   - If $T \vdash G_T$, then because $T$ is c.e., $\text{Prov}_T(\ulcorner G_T \urcorner)$ is true and provable in $T$ (by $\Sigma_1$-completeness), giving $T \vdash \neg G_T$ — contradicting consistency of $T$!
   - If $T$ is $\omega$-consistent (or via Rosser's trick replacing $\text{Prov}_T$ with *"provable before any shorter refutation"*), $T \nvdash \neg G_T$ as well! Thus $G_T$ is independent of $T$, and since $T \nvdash G_T$, $G_T$ is **true** in $\mathbb{N}$!
2. *Second Theorem*: Formalizing the First Theorem's soundness proof inside $T$ via the Hilbert–Bernays–Löb derivability conditions proves $T \vdash \text{Con}(T) \to G_T$. If $T \vdash \text{Con}(T)$, modus ponens would yield $T \vdash G_T$, contradicting the First Theorem! Hence **$T \nvdash \text{Con}(T)$** whenever $T$ is consistent! $\blacksquare$

### B. Computational Equivalence of $\text{RE}$ Undecidability & Incompleteness
Note a clean computability-theoretic proof of Gödel's First Theorem: if a consistent c.e. theory $T$ were *complete*, we could decide *every* true arithmetic sentence $\varphi$ (and hence solve the Halting Problem $H_{\text{TM}}$, since *"TM $M$ halts on $w$"* is a $\Sigma_1^0$ arithmetic sentence!) simply by enumerating all $T$-proofs in parallel until either $\varphi$ or $\neg \varphi$ appears! Because $H_{\text{TM}}$ is undecidable, no consistent c.e. theory capturing $\Sigma_1^0$ sentences can be complete.

### C. Parity Games & Quasi-Polynomial Breakthrough (Calude et al., *STOC* 2017)
In a Parity Game $\mathcal{G}$, the winning regions $W_0 \sqcup W_1 = V$ admit **positional (memoryless)** winning strategies (Emerson & Jutla, 1991), placing Parity Games in $\mathbf{NP} \cap \mathbf{coNP}$ (and $\mathbf{UP} \cap \mathbf{coUP}$, Jurdziński 1998). In 2017, **Calude, Jain, Khoussainov, Li & Stephan** shattered the $O(n^{c/2})$ exponential barrier by compressing the progress measure into a logarithmic-size register-game witness, solving Parity Games in $O(n^{\lceil \log_2 c \rceil + 6})$ quasi-polynomial time!

---

## 4. Worked Numerical Trace

1. **Diagonal Lemma Concrete Substitution Trace**:
   Let $\psi(x) \equiv \neg \text{Prov}_{\text{PA}}(x)$ and suppose hypothetically $\ulcorner \beta(x) \urcorner = 42$ where $\beta(x) \equiv \neg \text{Prov}_{\text{PA}}(\operatorname{diag}(x))$.
   - Set $G = \beta(\overline{42}) \equiv \neg \text{Prov}_{\text{PA}}(\operatorname{diag}(\overline{42}))$.
   - What is $\operatorname{diag}(42)$? By definition, substituting numeral $\overline{42}$ into formula $42$ ($\beta(x)$) yields $\beta(\overline{42}) = G$, so $\operatorname{diag}(42) = \ulcorner G \urcorner$!
   - Thus $\text{PA} \vdash \operatorname{diag}(\overline{42}) = \overline{\ulcorner G \urcorner}$, forcing $\text{PA} \vdash G \leftrightarrow \neg \text{Prov}_{\text{PA}}(\ulcorner G \urcorner)$—no circular syntax needed!
2. **4-Vertex Parity Game Attractor Trace**:
   Vertices $V_0 = \{v_0, v_2\}$ (Even owns), $V_1 = \{v_1, v_3\}$ (Odd owns); priorities $p(v_0)=1, p(v_1)=2, p(v_2)=3, p(v_3)=4$.
   Edges: $v_0 \to \{v_1, v_2\}$, $v_1 \to \{v_0, v_3\}$, $v_2 \to \{v_2\}$, $v_3 \to \{v_1\}$.
   - Priority $4$ (Even) node $v_3$ can be trapped by Odd? Look at $v_3 \to v_1 \to \{v_0, v_3\}$: if Odd at $v_1$ chooses $v_0$, Even at $v_0$ chooses $v_1$! On cycle $v_0 \leftrightarrow v_1$, priorities seen infinitely often are $\{1, 2\}$, max is **$2$ (Even wins!)**.
   - What if Odd at $v_1$ chooses $v_3$? Cycle $v_1 \leftrightarrow v_3$ has max priority **$4$ (Even wins!)**.
   - Node $v_2$ only self-loops ($p=3$, Odd wins!). Thus $W_0 = \{v_0, v_1, v_3\}$ and $W_1 = \{v_2\}$!

---

## 5. Complexity Comparison Table

| Formal Logic / Game Problem | Complexity / Decidability | Key Landmark Theorem |
| :--- | :--- | :--- |
| **Presburger Arithmetic ($\langle \mathbb{N}, + \rangle$)** | **Decidable** ($2^{2^{O(n)}}$) | Presburger (1929) quantifier elimination |
| **Real Closed Fields ($\langle \mathbb{R}, +, \times \rangle$)** | **Decidable** ($2^{O(n)}$ cylindrical alg.) | Tarski–Seidenberg Theorem (1948) |
| **Peano Arithmetic ($\langle \mathbb{N}, +, \times \rangle$)** | **Undecidable & Incomplete** | Gödel (1931), Church–Turing (1936) |
| **Parity Games** | $\mathbf{QP}$ ($O(n^{O(\log c)})$), in $\mathbf{UP} \cap \mathbf{coUP}$ | Calude, Jain, Khoussainov, Li & Stephan (*STOC* 2017) |
| **Simply Typed $\lambda$-Calculus Type Check** | $\mathbf{P}$ (linear / quasi-linear unification) | Curry–Howard Correspondence (Normalization holds!) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Ignoring $\omega$-Consistency / Rosser's Trick**: Gödel's original 1931 proof of $T \nvdash \neg G_T$ needed $\omega$-consistency (stronger than mere consistency), because a consistent yet unsound theory could prove $\text{Prov}_T(\ulcorner G_T \urcorner)$ for a *non-standard* proof number! Rosser (1936) removed $\omega$-consistency using $R_T \leftrightarrow \forall y (\text{Proof}_T(y, \ulcorner R_T \urcorner) \to \exists z < y \, \text{Proof}_T(z, \ulcorner \neg R_T \urcorner))$.
2. **Adding $G_T$ as an Axiom Does Not Complete Arithmetic**: Simply adding $G_T$ to $\text{PA}$ produces $\text{PA}' = \text{PA} + G_T$, which is still c.e. and consistent—so Gödel's theorem immediately generates a *new* true unprovable sentence $G_{\text{PA}'}$!
3. **Python Implementation Walkthrough ([`computability_and_logic.py`](../computability_and_logic.py))**:
   - `ParityGame`: Implements Zielonka / attractor-decomposition solver computing exact winning regions $(W_0, W_1)$ and positional strategies.
   - `BuchiAutomaton` & `type_check`: Implements $\omega$-automaton emptiness checking (lasso detection via SCCs) and Simply Typed $\lambda$-Calculus type inference (`Var`, `Lam`, `App`, `Arrow`).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`turing-machines-and-undecidability`](../01-turing-machines-and-undecidability/README.md) | [`program-logics-and-type-theory`](../../06-formal-verification-and-program-logics/03-program-logics-and-type-theory/README.md).
- **Verified References**: Gödel (1931, *Monatsh. Math. Phys.*); Calude, Jain, Khoussainov, Li & Stephan (2017, *STOC*); Turing (1936, DOI `10.1112/plms/s2-42.1.230`).
- **Mastery Check**:
  - [ ] Prove the Diagonal Lemma using $\operatorname{diag}(n)$ substitution and derive Gödel's First Incompleteness Theorem.
  - [ ] Explain why $\text{PA} \nvdash \text{Con}(\text{PA})$ follows from formalizing the First Incompleteness proof inside $\text{PA}$.
  - [ ] Prove that any consistent, complete c.e. extension of Robinson Arithmetic $Q$ would decide the Halting Problem.
  - [ ] Compute winning regions $(W_0, W_1)$ on a 4-vertex Parity Game and explain Calude et al.'s quasi-polynomial breakthrough.
