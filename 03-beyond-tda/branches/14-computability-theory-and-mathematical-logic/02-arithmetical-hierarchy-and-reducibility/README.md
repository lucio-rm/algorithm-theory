# Sub-Branch 14.2 — Arithmetical Hierarchy and Reducibility

> **Parent Branch**: [Computability Theory and Mathematical Logic](../README.md)  
> **Companion Module**: [`computability_and_logic.py`](../computability_and_logic.py)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Once a problem crosses the undecidability cliff, is there only one "degree of impossibility," or an entire infinite tower of harder and harder uncomputable problems? Consider two undecidable questions about programs:
- *"Does program $M$ halt on empty input?"* ($H_{\text{TM}}$): a single finite run witnesses YES ($\exists t$ — one existential quantifier!).
- *"Does program $M$ halt on **every** input?"* ($\text{TOTAL}$): no single finite witness suffices; you must verify $\forall x \exists t$—**two** alternating quantifiers! Even an oracle for the Halting Problem cannot decide $\text{TOTAL}$ without making infinitely many queries.

The **Arithmetical Hierarchy** ($\Sigma_k^0, \Pi_k^0, \Delta_k^0$) measures undecidability by counting **alternations of unbounded $\exists$ and $\forall$ quantifiers**, connecting directly to Turing jumps ($\emptyset, \emptyset', \emptyset'', \dots$) via **Post's Theorem**.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $R(x, y_1, \dots, y_k)$ | Decidable (computable / $\Delta_0^0$) predicate over $\mathbb{N}^{k+1}$. |
| $\Sigma_k^0$ | Sets $\{x \in \mathbb{N} : \exists y_1 \forall y_2 \exists y_3 \dots Q_k y_k \, R(x, y_1, \dots, y_k)\}$ ($k$ alternating blocks starting with $\exists$). |
| $\Pi_k^0$ | Complements of $\Sigma_k^0$: sets $\{x : \forall y_1 \exists y_2 \dots Q_k y_k \, R(x, y_1, \dots, y_k)\}$ (starting with $\forall$). |
| $\Delta_k^0 = \Sigma_k^0 \cap \Pi_k^0$ | Sets definable in both $k$-alternation forms (e.g., $\Delta_1^0 = \text{Decidable}$). |
| $B \le_T A$ | Turing reducibility: $B$ is decidable by an oracle Turing machine $M^A$. |
| $A' = \{e : M_e^A(e) \text{ halts}\}$ | **Turing jump** of oracle $A$ (halting problem relativized to $A$); $\emptyset^{(k)}$ is the $k$-th iterate. |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Quantifier Contraction & Hierarchy Strictness
Like-quantifier blocks ($\exists y_1 \exists y_2$ or $\forall y_1 \forall y_2$) collapse into a **single** quantifier using a computable pairing bijection $\langle \cdot, \cdot \rangle : \mathbb{N}^2 \to \mathbb{N}$ (e.g., Cantor pairing $\langle a, b \rangle = \frac{(a+b)(a+b+1)}{2} + b$):
$$\exists y_1 \exists y_2 \, R(x, y_1, y_2) \iff \exists z \, R(x, \pi_1(z), \pi_2(z)).$$
Thus *only* **alternations** between $\exists$ and $\forall$ increase hierarchy level! Bounded quantifiers ($\forall y < b$, $\exists y < b$) also preserve decidability and add zero alternations.

**Theorem 3.1 (Arithmetical Hierarchy Strictness).** *For every $k \ge 1$, $\Sigma_k^0 \neq \Pi_k^0$ and $\Sigma_k^0 \cup \Pi_k^0 \subsetneq \Delta_{k+1}^0$.*

*Proof (Diagonalization).*
Let $U_k(e, x)$ be a universal $\Sigma_k^0$ predicate (enumerating all $\Sigma_k^0$ sets by Kleene's normal form using a universal decidable $T$-predicate: $x \in W_e^{(k)} \iff \exists y_1 \forall y_2 \dots Q_k y_k \, T_k(e, x, y_1, \dots, y_k)$). Clearly $D_k = \{ e \in \mathbb{N} : e \in W_e^{(k)} \} \in \Sigma_k^0$.
Suppose for contradiction that $\overline{D_k} \in \Sigma_k^0$ (which would hold if $\Sigma_k^0 = \Pi_k^0$). Then $\overline{D_k} = W_{e^*}^{\,(k)}$ for some index $e^* \in \mathbb{N}$. Evaluating membership at $e^*$ gives:
$$e^* \in \overline{D_k} \iff e^* \in W_{e^*}^{\,(k)} \iff e^* \in D_k,$$
a contradiction! Thus $\overline{D_k} \in \Pi_k^0 \setminus \Sigma_k^0$, proving $\Sigma_k^0 \neq \Pi_k^0$ for every $k \ge 1$. $\blacksquare$

### B. Post's Theorem: Quantifier Alternations = Turing Jumps (1948)
**Theorem 3.2 (Post's Theorem).** *For every $k \ge 1$ and set $B \subseteq \mathbb{N}$:*
1. $B \in \Sigma_k^0$ if and only if $B$ is computably enumerable in $\emptyset^{(k-1)}$ ($B \in \mathbf{RE}^{\emptyset^{(k-1)}}$).
2. $B \in \Delta_{k+1}^0$ if and only if $B \le_T \emptyset^{(k)}$ (decidable with an oracle for the $k$-th Turing jump).
3. $\emptyset^{(k)}$ is $\Sigma_k^0$-complete under $\le_m$!

*Proof Idea (Step-by-Step Induction on $k$).*
- For $k = 1$: $B \in \Sigma_1^0 \iff B = \{x : \exists t \, R(x, t)\} \iff B \in \mathbf{RE} = \mathbf{RE}^{\emptyset^{(0)}}$, and $\Delta_1^0 = \mathbf{RE} \cap \mathbf{coRE} = \mathbf{R}$ ($\le_T \emptyset$).
- Inductive step ($k \to k+1$): Given $B = \{x : \exists y \, P(x, y)\}$ with $P \in \Pi_k^0$: by the inductive hypothesis, $P \in \Pi_k^0 \implies \overline{P} \in \Sigma_k^0 \implies P \le_T \emptyset^{(k)}$! Thus an oracle machine with $\emptyset^{(k)}$ can test $P(x, y)$ in $O(1)$ oracle steps and search for $y = 0, 1, 2, \dots$, proving $B \in \mathbf{RE}^{\emptyset^{(k)}}$. Conversely, simulating an $\mathbf{RE}^{\emptyset^{(k)}}$ machine needs only an $\exists t$ (halting time) quantifier over a bounded sequence of $\emptyset^{(k)}$-oracle queries; replacing positive/negative $\emptyset^{(k)}$ queries using bounded quantifier swapping pushes $\emptyset^{(k)}$ into $\Pi_k^0$, yielding $\exists y \, \Pi_k^0 = \Sigma_{k+1}^0$. $\blacksquare$

---

## 4. Worked Numerical Trace

Classify three canonical program-verification problems by **prenex quantifier reduction** (letting $H(M, x, t)$ be the decidable predicate *"TM $M$ halts on input $x$ within $\le t$ steps"* and $A(M, x, t)$ be *"$M$ accepts $x$ within $\le t$ steps"*):

1. **$\text{TOTAL} = \{\langle M \rangle : M \text{ halts on all } x \in \mathbb{N}\}$**:
   - Formula: $\forall x \, \exists t \; H(M, x, t)$.
   - Quantifier prefix: $\forall \exists$ over decidable $H \implies \mathbf{\Pi_2^0}$-complete! (Equivalent to $H_{\text{TM}}' = \emptyset''$ up to complement? Wait: $\overline{\text{TOTAL}}$ is $\Sigma_2^0$, while $\text{FINITE}$ is $\Sigma_2^0$-complete; actually $\text{TOTAL}$ is $\Pi_2^0$-complete!)
2. **$\text{FINITE} = \{\langle M \rangle : |L(M)| < \infty\}$**:
   - Formula: *"There exists a length bound $B$ such that for all $x > B$ and all runtimes $t$, $M$ does not accept $x$ in $\le t$ steps"*:
     $$\exists B \, \forall x \, \forall t \; \big((x > B) \implies \neg A(M, x, t)\big).$$
   - Collapse the two adjacent universal quantifiers $\forall x \, \forall t$ via pairing $z = \langle x, t \rangle$:
     $$\exists B \, \forall z \; \big((\pi_1(z) > B) \implies \neg A(M, \pi_1(z), \pi_2(z))\big).$$
   - Quantifier prefix: $\exists \forall$ over decidable predicate $\implies \mathbf{\Sigma_2^0}$-complete!
3. **$\text{COF} = \{\langle M \rangle : |\mathbb{N} \setminus L(M)| < \infty\}$** (Co-finite languages):
   - *"There exists $B$ such that for all $x > B$, there exists $t$ such that $A(M, x, t)$"*:
     $$\exists B \, \forall x \, \exists t \; \big((x \le B) \lor A(M, x, t)\big) \implies \mathbf{\Sigma_3^0}\text{-complete!}$$
   Even an oracle for the Halting Problem ($\emptyset'$) **cannot** decide whether a program's language is finite ($\Sigma_2^0$) or co-finite ($\Sigma_3^0$)!

---

## 5. Complexity Comparison Table

| Hierarchy Level | Oracle Equivalent (Post) | Canonical Complete Problem | Verification Meaning |
| :--- | :--- | :--- | :--- |
| **$\Delta_1^0$** | $\le_T \emptyset$ (Decidable) | Bounded Halting, 2-SAT | Always terminates |
| **$\Sigma_1^0 / \Pi_1^0$** | $\mathbf{RE} / \mathbf{coRE}$ | $H_{\text{TM}}$ ($\Sigma_1^0$) / $E_{\text{TM}}$ ($\Pi_1^0$) | Safety properties ($\Pi_1^0$: finite counterexample!) |
| **$\Sigma_2^0 / \Pi_2^0$** | $\mathbf{RE}^{\emptyset'} / \mathbf{coRE}^{\emptyset'}$ | $\text{FINITE}$ ($\Sigma_2^0$) / $\text{TOTAL}$ ($\Pi_2^0$) | Liveness properties ($\Pi_2^0$: $\forall x \exists t$) |
| **$\Sigma_3^0 / \Pi_3^0$** | $\mathbf{RE}^{\emptyset''} / \mathbf{coRE}^{\emptyset''}$ | $\text{COF}$ ($\Sigma_3^0$) | Asymptotic / co-finite program properties |
| **$\text{c.e.}$ Intermediate** | $\emptyset <_T A <_T \emptyset'$ | Friedberg–Muchnik priority sets | Negative answer to Post's Problem (1956/1957) |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Quantifier Counting Without Contraction**: Writing $\exists B \forall x \forall t$ and calling it "level 3" ($\Sigma_3^0$) is a classic error! Consecutive identical quantifiers ($\forall x \forall t$) always collapse via Cantor pairing into one $\forall z$, so $\exists B \forall x \forall t$ is $\Sigma_2^0$, **not** $\Sigma_3^0$.
2. **$\le_m$ vs. $\le_T$ Confusion**: Under Turing reducibility $\le_T$, a set and its complement are equivalent ($A \equiv_T \overline{A}$), so $H_{\text{TM}} \equiv_T E_{\text{TM}}$; under many-one reducibility $\le_m$, they are strictly incomparable ($H_{\text{TM}} \not\le_m \overline{H_{\text{TM}}}$ because $\Sigma_1^0 \neq \Pi_1^0$)!
3. **Python Correspondence**: Explore Turing simulation and logic decision engines in [`computability_and_logic.py`](../computability_and_logic.py) and [`exercises/solutions.md`](../exercises/solutions.md).

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`turing-machines-and-undecidability`](../01-turing-machines-and-undecidability/README.md) | [`abstract-interpretation-and-model-checking`](../../06-formal-verification-and-program-logics/02-abstract-interpretation-and-model-checking/README.md).
- **Verified References**: Rogers (1987, *Theory of Recursive Functions and Effective Computability*); Soare (2016, *Turing Computability*); Turing (1936, DOI `10.1112/plms/s2-42.1.230`).
- **Mastery Check**:
  - [ ] Prove $\Sigma_k^0 \neq \Pi_k^0$ for every $k \ge 1$ using diagonalization over a universal $\Sigma_k^0$ predicate.
  - [ ] State Post's Theorem linking $\Sigma_k^0$ and $\Delta_{k+1}^0$ to iterated Turing jumps $\emptyset^{(k)}$.
  - [ ] Classify $H_{\text{TM}}, E_{\text{TM}}, \text{TOTAL}, \text{FINITE}, \text{COF}$ by prenex quantifier reduction with Cantor pairing.
  - [ ] Distinguish $\le_m$-incomparability ($\Sigma_1^0$ vs. $\Pi_1^0$) from $\le_T$-equivalence ($\emptyset' \equiv_T \overline{\emptyset'}$).
