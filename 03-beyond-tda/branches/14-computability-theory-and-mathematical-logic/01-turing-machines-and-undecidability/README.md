# Sub-Branch 14.1 — Turing Machines and Undecidability

> **Parent Branch**: [Computability Theory and Mathematical Logic](../README.md)  
> **Companion Modules**: [`turing_machine.py`](../turing_machine.py) (`TuringMachine`, `build_binary_incrementer`) | [`computability_and_logic.py`](../computability_and_logic.py) (`PostCorrespondenceProblem`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Before designing fast algorithms, computer science must ask an even more basic question: *which problems can be solved by any computer at all, even with unlimited time and memory?* Alan Turing (1936) formalized mechanical computation via the **Turing Machine** and immediately proved by diagonalization that **the Halting Problem $H_{\text{TM}}$ is undecidable**—no general program can inspect arbitrary source code and always predict whether it will halt or loop forever.

Even stronger, **Rice's Theorem** proves that *every* non-trivial question about what a program computes (not its syntax, but its semantic behavior/language $L(M)$) is undecidable! And **Post's Correspondence Problem (PCP)** translates Turing machine computation histories into simple tile-matching puzzles, allowing undecidability to flow into context-free grammar ambiguity, matrix mortality, and type checking.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{acc}}, q_{\text{rej}})$ | Deterministic Turing machine with finite states $Q$, input alphabet $\Sigma \subset \Gamma$, blank $\sqcup \in \Gamma \setminus \Sigma$, transition $\delta : Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$. |
| $\langle M \rangle \in \{0, 1\}^*$ | Canonical binary encoding of Turing machine $M$; $L(M)$ is the language accepted by $M$. |
| $A_{\text{TM}},\, H_{\text{TM}}$ | Acceptance language $\{\langle M, w \rangle : M \text{ accepts } w\}$ and Halting language $\{\langle M, w \rangle : M \text{ halts on } w\}$. |
| $A \le_m B$ | Many-one (mapping) reduction: computable $f : \Sigma^* \to \Sigma^*$ satisfying $w \in A \iff f(w) \in B$. |
| $\mathcal{P} \subseteq \text{RE}$ | Semantic property of Turing-recognizable languages ($L(M_1) = L(M_2) \implies (\langle M_1 \rangle \in L_{\mathcal{P}} \iff \langle M_2 \rangle \in L_{\mathcal{P}})$). |

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Turing's Diagonalization Proof of Undecidability of $A_{\text{TM}}$ (1936)
**Theorem 3.1 (Turing, 1936).** *The acceptance language $A_{\text{TM}} = \{\langle M, w \rangle : M \text{ accepts } w\}$ is Turing-recognizable ($\mathbf{RE}$) yet undecidable.*

*Proof (Step-by-Step Diagonalization).*
1. **Recognizability**: A Universal Turing Machine $U$ simulates $M$ step-by-step on $w$, accepting iff $M$ enters $q_{\text{acc}}$ (looping if $M$ loops). Thus $A_{\text{TM}} \in \mathbf{RE}$.
2. **Undecidability**: Suppose for contradiction a decider $H$ decides $A_{\text{TM}}$ (always halting with `accept` if $M$ accepts $w$, and `reject` otherwise).
3. Construct a new Turing machine $D$ that takes $\langle M \rangle$ as input, runs $H$ on $\langle M, \langle M \rangle \rangle$, and **inverts** $H$'s answer:
   $$D(\langle M \rangle) = \begin{cases} \text{reject} & \text{if } H(\langle M, \langle M \rangle \rangle) = \text{accept}, \\ \text{accept} & \text{if } H(\langle M, \langle M \rangle \rangle) = \text{reject}. \end{cases}$$
4. Since $H$ always halts, $D$ always halts. Feed $D$ its own encoding $\langle D \rangle$:
   $$D \text{ accepts } \langle D \rangle \iff H(\langle D, \langle D \rangle \rangle) = \text{reject} \iff D \text{ does not accept } \langle D \rangle.$$
   This logical contradiction proves no decider $H$ can exist! $\blacksquare$

### B. Rice's Theorem & Reductions via Computation Histories
**Theorem 3.2 (Rice, 1953).** *Let $\mathcal{P}$ be any non-trivial semantic property of Turing-recognizable languages ($\emptyset \neq \mathcal{P} \neq \mathbf{RE}$). Then $L_{\mathcal{P}} = \{\langle M \rangle : L(M) \in \mathcal{P}\}$ is undecidable.*

*Proof.* Without loss of generality assume $\emptyset \notin \mathcal{P}$ (otherwise replace $\mathcal{P}$ with $\overline{\mathcal{P}}$, which has the same decidability). Because $\mathcal{P} \neq \emptyset$, pick some machine $M_{\text{yes}}$ with $L(M_{\text{yes}}) \in \mathcal{P}$. We give a mapping reduction $A_{\text{TM}} \le_m L_{\mathcal{P}}$: given $\langle M, w \rangle$, construct code for a machine $M'$ that on input $x$:
1. Ignores $x$ temporarily and simulates $M$ on $w$.
2. If $M$ accepts $w$, then $M'$ runs $M_{\text{yes}}$ on $x$ and mirrors its output.
Note constructing $\langle M' \rangle$ is syntactic and takes $O(|\langle M, w \rangle|)$ time (we do *not* run $M$ during the reduction!).
- If $\langle M, w \rangle \in A_{\text{TM}}$: step 1 succeeds, so $L(M') = L(M_{\text{yes}}) \in \mathcal{P}$, hence $\langle M' \rangle \in L_{\mathcal{P}}$.
- If $\langle M, w \rangle \notin A_{\text{TM}}$: step 1 never enters $q_{\text{acc}}$, so $M'$ rejects or loops on every $x$: $L(M') = \emptyset \notin \mathcal{P}$, hence $\langle M' \rangle \notin L_{\mathcal{P}}$.
Since $A_{\text{TM}}$ is undecidable, $L_{\mathcal{P}}$ must also be undecidable! $\blacksquare$

---

## 4. Worked Numerical Trace

1. **Turing Machine Trace: Binary Incrementer (`build_binary_incrementer`)**:
   Compute $n + 1$ on input `1011` ($11_{10}$) starting at leftmost symbol with state $q_R$ (scan right to blank $\sqcup$):
   - Pass right: `(q_R, '1011') -> ... -> (q_C, '1011' at pos 3)` (enter carry state $q_C$ moving left).
   - Cell 3 (`'1'`): flip to `'0'`, stay in $q_C$, move left. Tape: `'1010'`.
   - Cell 2 (`'1'`): flip to `'0'`, stay in $q_C$, move left. Tape: `'1000'`.
   - Cell 1 (`'0'`): flip to `'1'`, enter $q_{\text{acc}}$ and **halt**! Final tape: `'1100'` ($12_{10}$)!
2. **Post's Correspondence Problem (PCP) Domino Trace**:
   Given 4 domino types $D_1 = \begin{bmatrix} b \\ ca \end{bmatrix}, \; D_2 = \begin{bmatrix} a \\ ab \end{bmatrix}, \; D_3 = \begin{bmatrix} ca \\ a \end{bmatrix}, \; D_4 = \begin{bmatrix} abc \\ c \end{bmatrix}$:
   - Sequence $(2, 1, 3, 2, 4)$ produces:
     - Top string: $t_2 t_1 t_3 t_2 t_4 = \texttt{a} \cdot \texttt{b} \cdot \texttt{ca} \cdot \texttt{a} \cdot \texttt{abc} = \texttt{abcaaabc}$.
     - Bottom string: $b_2 b_1 b_3 b_2 b_4 = \texttt{ab} \cdot \texttt{ca} \cdot \texttt{a} \cdot \texttt{ab} \cdot \texttt{c} = \texttt{abcaaabc}$.
   Both concatenations match identically (`abcaaabc`)! Yet for arbitrary domino sets (even just $5$ dominoes, Neary 2015), deciding whether *any* finite matching sequence exists is undecidable!

---

## 5. Complexity Comparison Table

| Language / Problem | Classification | Recognizable ($\mathbf{RE}$)? | co-Recognizable ($\mathbf{coRE}$)? |
| :--- | :--- | :--- | :--- |
| **Bounded Halting (`HALT_k`)** | Decidable ($\mathbf{R}$) | Yes | Yes |
| **$A_{\text{TM}}, H_{\text{TM}}, \text{PCP}$** | Undecidable, $\mathbf{RE}$-complete | **Yes** (simulate until accept) | **No** |
| **$\overline{A_{\text{TM}}}, E_{\text{TM}} = \{M : L(M)=\emptyset\}$** | Undecidable, $\mathbf{coRE}$-complete | **No** | **Yes** (witness $w$ refutes $E_{\text{TM}}$) |
| **$EQ_{\text{TM}} = \{(M_1, M_2) : L(M_1)=L(M_2)\}$** | Neither $\mathbf{RE}$ nor $\mathbf{coRE}$ ($\Pi_2^0$-complete) | **No** | **No** |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Syntactic vs. Semantic Misapplication of Rice's Theorem**: Asking *"Does $M$ have at most $10$ states?"* or *"Does $M$ halt on empty input within $100$ steps?"* is **decidable**! Rice's Theorem applies *exclusively* to properties of the *language* $L(M)$, never to syntactic properties of $\langle M \rangle$ or bounded-resource runs.
2. **Executing $M$ Inside the Reduction $f$**: A common student error when proving $A_{\text{TM}} \le_m L_{\mathcal{P}}$ is writing *"Run $M$ on $w$; if it halts, output $M_{\text{yes}}$"*. That makes $f$ **uncomputable**! The reduction must *compile* the simulation of $M(w)$ into the source code $\langle M' \rangle$ without executing it.
3. **Python Implementation Walkthrough ([`turing_machine.py`](../turing_machine.py), [`computability_and_logic.py`](../computability_and_logic.py))**:
   - `TuringMachine` & `build_binary_incrementer`: Explicit deterministic TM simulator with step bounds and tape snapshots.
   - `PostCorrespondenceProblem`: BFS solver over bounded domino chains for decidable finite-depth PCP instances.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`reductions-and-complexity`](../../../../01-core-tda/reductions-and-complexity/README.md) | [`algorithmic-information-and-kolmogorov`](../../08-information-theory-and-coding/03-algorithmic-information-and-kolmogorov/README.md).
- **Verified References**: Turing (1936, DOI `10.1112/plms/s2-42.1.230`); Sipser (2012, *Introduction to the Theory of Computation*, 3rd ed.).
- **Mastery Check**:
  - [ ] Prove $A_{\text{TM}}$ is undecidable by diagonalization and show $A_{\text{TM}} \le_m H_{\text{TM}}$.
  - [ ] Prove Rice's Theorem and explain why syntactic/bounded-step questions evade it.
  - [ ] Trace a binary incrementer TM and verify a 5-step PCP match.
  - [ ] Prove why $L \in \mathbf{R} \iff L \in \mathbf{RE} \cap \mathbf{coRE}$.
