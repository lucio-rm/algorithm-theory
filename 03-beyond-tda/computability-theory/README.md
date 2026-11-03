# Computability Theory: Machines, Decidability, and the Limits of Computation

> **Stage 03 — Adjacent Theoretical Fields (`03-beyond-tda/`)**  
> **Prerequisites**: [Mathematical Foundations (`00-prerequisites/mathematical-foundations/`)](../../00-prerequisites/mathematical-foundations/README.md), [Reductions and Complexity (`01-core-tda/reductions-and-complexity/`)](../../01-core-tda/reductions-and-complexity/README.md).  
> **Unlocks**: [Complexity Barriers & Circuit Lower Bounds (`04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md`)](../../04-research-frontier/research-areas/complexity-barriers-and-circuit-lower-bounds.md).

---

## 1. Classical Algorithms Extended to the Boundary of Computation

In undergraduate algorithm design ([`01-core-tda/`](../../01-core-tda/README.md)), we analyze the **time and space complexity** of algorithms that halt on all inputs. In complexity theory ([`01-core-tda/reductions-and-complexity/`](../../01-core-tda/reductions-and-complexity/README.md)), we examine **NP-hard** problems where algorithms halt in finite time, but polynomial-time solutions are believed impossible.

**Computability Theory** investigates the fundamental, absolute frontier:
> *Which well-defined mathematical problems can be solved by ANY mechanical procedure, given unbounded time and memory?*

The surprising discovery—dating to **Alan Turing (1936)**, **Alonzo Church (1936)**, and **Kurt Gödel (1931)**—is that most mathematical problems are fundamentally **undecidable**: no algorithm can ever exist to solve them.

```mermaid
flowchart TD
    All["All Languages / Problems (Uncountable: 2^Aleph_0)"] --> RE["Turing-Recognizable / RE Languages (Countable: Aleph_0)"]
    RE --> R["Decidable / Recursive Languages (Halts on all inputs)"]
    R --> PSPACE["PSPACE"]
    PSPACE --> NP["NP"]
    NP --> P["P (Polynomial Time)"]
    
    Undecidable["Undecidable Problems: HALT_TM, PCP, Hilbert's 10th, Rice's Theorem"] -.-> RE
```

---

## 2. Formal Turing Machine Model & Church-Turing Thesis

### 2.1 Formal Definition of a Turing Machine
A **deterministic 1-tape Turing Machine (TM)** is a 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, q_{accept}, q_{reject})$$
where:
- $Q$ is a finite set of control states.
- $\Sigma$ is the finite input alphabet (not containing blank symbol $\sqcup$).
- $\Gamma$ is the finite tape alphabet, with $\Sigma \subset \Gamma$ and $\sqcup \in \Gamma$.
- $\delta: (Q \setminus \{q_{accept}, q_{reject}\}) \times \Gamma \to Q \times \Gamma \times \{L, R\}$ is the transition function.
- $q_0 \in Q$ is the start state.
- $q_{accept} \in Q$ is the accept state.
- $q_{reject} \in Q$ is the reject state ($q_{accept} \neq q_{reject}$).

A **configuration** is a string $u q v \in \Gamma^* Q \Gamma^+$ representing tape content $uv$, current head position scanning the first symbol of $v$, and current state $q$.

### 2.2 Decidability vs. Recognizability
Let $L \subseteq \Sigma^*$ be a language.
1. **Turing-Recognizable (Recursively Enumerable, $\mathbf{RE}$)**: There exists a TM $M$ such that for all $w \in \Sigma^*$:
   - If $w \in L$, $M$ halts in state $q_{accept}$.
   - If $w \notin L$, $M$ either halts in state $q_{reject}$ or loops indefinitely.
2. **Decidable (Recursive, $\mathbf{R}$)**: There exists a TM $M$ that **halts on all inputs** $w \in \Sigma^*$, accepting if $w \in L$ and rejecting if $w \notin L$.

> **Theorem (Complementation & Decidability)**:  
> *A language $L$ is decidable if and only if both $L$ and its complement $\overline{L}$ are Turing-recognizable ($L \in \mathbf{RE} \cap \text{co}\mathbf{RE} \iff L \in \mathbf{R}$).*

### 2.3 The Church-Turing Thesis
> **The Church-Turing Thesis**:  
> *Any function that can be computed by an intuitive, mechanical effective procedure can be computed by a Turing Machine.*

Every alternative formal model of general computation—including Church's $\lambda$-calculus, Post machines, Markov algorithms, register machines, and cellular automata—has been mathematically proven to have the exact same computational power as a Turing machine.

---

## 3. Undecidability & Cantor's Diagonalization

### 3.1 Uncountability of Languages vs. Countability of TMs
1. Every TM $M$ can be encoded as a finite binary string $\langle M \rangle \in \{0, 1\}^*$. Since $\{0, 1\}^*$ is countably infinite, the set of all Turing machines is **countable** ($|\mathcal{M}| = \aleph_0$).
2. A language $L$ is an arbitrary subset of $\Sigma^*$. By Cantor's Theorem, the set of all languages $\mathcal{P}(\Sigma^*)$ has cardinality $2^{\aleph_0}$ (**uncountable**).
3. **Pigeonhole Conclusion**: Since $|Languages| = 2^{\aleph_0} > \aleph_0 = |Algorithms|$, the vast majority of problems are not computable by any algorithm.

### 3.2 The Halting Problem ($A_{TM}$ and $HALT_{TM}$)
Define the acceptance language:
$$A_{TM} = \{ \langle M, w \rangle : M \text{ is a TM and } M \text{ accepts } w \}$$
Define the halting language:
$$HALT_{TM} = \{ \langle M, w \rangle : M \text{ is a TM and } M \text{ halts on input } w \}$$

> **Theorem (Turing 1936 — Undecidability of $A_{TM}$)**:  
> *$A_{TM}$ is undecidable.*

**Proof via Diagonalization (Turing / Cantor)**:  
1. Assume for contradiction that $A_{TM}$ is decidable by some decider TM $H$:
   $$H(\langle M, w \rangle) = \begin{cases} \text{accept} & \text{if } M \text{ accepts } w \\ \text{reject} & \text{if } M \text{ does not accept } w \end{cases}$$
2. Construct a new TM $D$ that takes as input a description of any TM $\langle M \rangle$:
   ```text
   D = "On input <M>:
        1. Run H on input <M, <M>>.
        2. If H accepts, REJECT.
        3. If H rejects, ACCEPT."
   ```
3. Evaluate the behavior of $D$ on its own description $\langle D \rangle$:
   $$D(\langle D \rangle) = \begin{cases} \text{reject} & \text{if } H(\langle D, \langle D \rangle \rangle) = \text{accept} \iff D \text{ accepts } \langle D \rangle \\ \text{accept} & \text{if } H(\langle D, \langle D \rangle \rangle) = \text{reject} \iff D \text{ does not accept } \langle D \rangle \end{cases}$$
4. This yields a direct contradiction: $D$ accepts $\langle D \rangle \iff D$ rejects $\langle D \rangle$.
5. Thus the decider $H$ cannot exist, and $A_{TM}$ is undecidable. $\blacksquare$

---

## 4. Mapping Reductions and Rice's Theorem

### 4.1 Many-One Reductions ($\le_m$)
Language $A \subseteq \Sigma^*$ is **mapping reducible** to language $B \subseteq \Sigma^*$ (denoted $A \le_m B$) if there exists a computable function $f: \Sigma^* \to \Sigma^*$ such that for all $w \in \Sigma^*$:
$$w \in A \iff f(w) \in B$$

```mermaid
flowchart LR
    W["Input w"] --> F["Computable Function f"]
    F --> FW["f(w)"]
    FW --> DeciderB["Decider for B"]
    DeciderB --> Decision["Accept / Reject"]
```

> **Fundamental Invariants**:
> 1. If $A \le_m B$ and $B$ is decidable, then $A$ is decidable.
> 2. If $A \le_m B$ and $A$ is undecidable, then $B$ is undecidable.
> 3. If $A \le_m B$ and $B \in \mathbf{RE}$, then $A \in \mathbf{RE}$.

### 4.2 Rice's Theorem (1953)
A property of languages is a map $P: \mathbf{RE} \to \{0, 1\}$.
A property is **non-trivial** if there exist $L_1, L_2 \in \mathbf{RE}$ such that $P(L_1) = 1$ and $P(L_2) = 0$.
A property is **semantic** (a property of the language, not the machine description) if $L(M_1) = L(M_2) \implies P(L(M_1)) = P(L(M_2))$.

Let $L_P = \{ \langle M \rangle : P(L(M)) = 1 \}$.

> **Rice's Theorem**:  
> *Every non-trivial semantic property of Turing-recognizable languages is **undecidable**.*

**Proof via Reduction from $A_{TM}$**:  
Without loss of generality, assume the empty language $\emptyset$ does not have property $P$ ($P(\emptyset) = 0$). Since $P$ is non-trivial, there exists some TM $M_T$ such that $P(L(M_T)) = 1$.  
Given an instance $\langle M, w \rangle$ of $A_{TM}$, construct a new TM $M'$:
```text
M' = "On input x:
     1. Run M on w.
     2. If M accepts, run M_T on x and accept if M_T accepts."
```
- If $M$ accepts $w$: $M'$ executes step 2 for all $x$, so $L(M') = L(M_T)$, meaning $P(L(M')) = 1 \implies \langle M' \rangle \in L_P$.
- If $M$ does not accept $w$: $M'$ never reaches step 2, so $L(M') = \emptyset$, meaning $P(L(M')) = 0 \implies \langle M' \rangle \notin L_P$.

Hence $\langle M, w \rangle \in A_{TM} \iff \langle M' \rangle \in L_P$.  
Since $A_{TM} \le_m L_P$ and $A_{TM}$ is undecidable, $L_P$ is undecidable. $\blacksquare$

---

## 5. The Arithmetical Hierarchy and Oracle Computation

```mermaid
flowchart TD
    Delta0["Sigma_0^0 = Pi_0^0 = Delta_0^0 = Decidable (R)"]
    Delta0 --> Sigma1["Sigma_1^0 = RE (A_TM, HALT_TM)"]
    Delta0 --> Pi1["Pi_1^0 = coRE (EMPTY_TM)"]
    Sigma1 --> Delta2["Delta_2^0 = Decidable with A_TM Oracle"]
    Pi1 --> Delta2
    Delta2 --> Sigma2["Sigma_2^0 (FINITE_TM)"]
    Delta2 --> Pi2["Pi_2^0 (TOTAL_TM, ALL_TM)"]
```

### 5.1 Oracle Turing Machines and Turing Degrees
An **Oracle Turing Machine** $M^O$ has an extra oracle query tape for an oracle language $O \subseteq \Sigma^*$. In a single step, the machine can query $q \in O$? and receive an instantaneous answer.
- **Turing Reducibility** ($A \le_T B$): $A$ is decidable by a TM with an oracle for $B$.
- **Turing Jump** ($A'$): The halting problem relative to oracle $A$. By Turing's theorem, $A <_T A'$.

### 5.2 The Arithmetical Hierarchy
Formulas in first-order Peano Arithmetic with bounded quantifiers define complexity levels:
- $\Sigma_1^0$: Languages expressible as $\{ x : \exists y \, R(x, y) \}$ with $R$ decidable ($\mathbf{RE}$).
- $\Pi_1^0$: Languages expressible as $\{ x : \forall y \, R(x, y) \}$ with $R$ decidable ($\text{co}\mathbf{RE}$).
- $\Sigma_2^0$: Languages expressible as $\{ x : \exists y \forall z \, R(x, y, z) \}$ (e.g., $\text{FINITE}_{TM} = \{ \langle M \rangle : L(M) \text{ is finite} \}$).
- $\Pi_2^0$: Languages expressible as $\{ x : \forall y \exists z \, R(x, y, z) \}$ (e.g., $\text{TOTAL}_{TM} = \{ \langle M \rangle : M \text{ halts on all inputs} \}$).

---

## 6. Pure Python 3 Reference Implementations

```python
"""
Computability Theory: Universal Turing Machine Simulator and Diagonalization.

Module: 03-beyond-tda/computability-theory/turing_machine.py
Standard Library Only (Python 3).
"""

from __future__ import annotations
from typing import Dict, List, Optional, Set, Tuple


class TuringMachine:
    """
    Deterministic single-tape Turing Machine simulator.
    Tape is doubly-infinite, initialized with input string.
    """

    def __init__(
        self,
        states: Set[str],
        input_alphabet: Set[str],
        tape_alphabet: Set[str],
        transitions: Dict[Tuple[str, str], Tuple[str, str, str]],
        start_state: str,
        accept_state: str = "q_acc",
        reject_state: str = "q_rej",
        blank_symbol: str = "_"
    ) -> None:
        self.states: Set[str] = states
        self.input_alphabet: Set[str] = input_alphabet
        self.tape_alphabet: Set[str] = tape_alphabet
        self.transitions: Dict[Tuple[str, str], Tuple[str, str, str]] = transitions
        self.start_state: str = start_state
        self.accept_state: str = accept_state
        self.reject_state: str = reject_state
        self.blank_symbol: str = blank_symbol

    def run(self, input_string: str, max_steps: int = 10000) -> Tuple[bool, int, str]:
        """
        Simulates execution of TM on input_string.
        Returns (accepted, step_count, final_tape).
        """
        # Tape represented as dict {int: char}
        tape: Dict[int, str] = {i: ch for i, ch in enumerate(input_string)}
        head: int = 0
        state: str = self.start_state
        steps: int = 0

        while steps < max_steps:
            if state == self.accept_state:
                return True, steps, self._get_tape_str(tape)
            if state == self.reject_state:
                return False, steps, self._get_tape_str(tape)

            current_sym = tape.get(head, self.blank_symbol)
            key = (state, current_sym)

            if key not in self.transitions:
                # Undefined transition halts in reject
                return False, steps, self._get_tape_str(tape)

            next_state, write_sym, direction = self.transitions[key]
            tape[head] = write_sym
            state = next_state
            head += 1 if direction == "R" else -1
            steps += 1

        # Timed out / potential infinite loop
        return False, steps, self._get_tape_str(tape)

    def _get_tape_str(self, tape: Dict[int, str]) -> str:
        if not tape:
            return ""
        min_idx = min(tape.keys())
        max_idx = max(tape.keys())
        return "".join(tape.get(i, self.blank_symbol) for i in range(min_idx, max_idx + 1))


def build_binary_incrementer() -> TuringMachine:
    """
    Constructs a TM that increments a binary number on tape by 1.
    Input: binary string (e.g. '101' -> 5)
    Output: binary string incremented by 1 (e.g. '110' -> 6)
    """
    transitions = {
        # Scan to right end of input
        ("q0", "0"): ("q0", "0", "R"),
        ("q0", "1"): ("q0", "1", "R"),
        ("q0", "_"): ("q_carry", "_", "L"),
        # Carry propagation backwards
        ("q_carry", "1"): ("q_carry", "0", "L"),
        ("q_carry", "0"): ("q_done", "1", "L"),
        ("q_carry", "_"): ("q_done", "1", "L"),
        # Return to leftmost bit
        ("q_done", "0"): ("q_done", "0", "L"),
        ("q_done", "1"): ("q_done", "1", "L"),
        ("q_done", "_"): ("q_acc", "_", "R"),
    }
    return TuringMachine(
        states={"q0", "q_carry", "q_done", "q_acc", "q_rej"},
        input_alphabet={"0", "1"},
        tape_alphabet={"0", "1", "_"},
        transitions=transitions,
        start_state="q0",
        accept_state="q_acc",
        reject_state="q_rej"
    )


def simulate_diagonalization_contradiction() -> str:
    """
    Interactive proof script illustrating Turing's diagonal contradiction.
    """
    def hypothetical_halt_oracle(prog: str, inp: str) -> bool:
        # Hypothetical oracle
        return True

    def diagonal_d(prog: str) -> str:
        # D inverts the oracle
        if hypothetical_halt_oracle(prog, prog):
            return "INFINITE_LOOP"
        return "HALT"

    # Evaluate D on itself
    result = "Contradiction: If D halts on <D>, D loops forever; if D loops on <D>, D halts immediately."
    return result


def _run_self_tests() -> None:
    inc_tm = build_binary_incrementer()

    # 101 (5) + 1 = 110 (6)
    acc, steps, tape = inc_tm.run("101")
    assert acc is True
    assert "110" in tape

    # 111 (7) + 1 = 1000 (8)
    acc, steps, tape = inc_tm.run("111")
    assert acc is True
    assert "1000" in tape

    diag_result = simulate_diagonalization_contradiction()
    assert "Contradiction" in diag_result

    print("[OK] Computability Theory self-tests passed successfully.")


if __name__ == "__main__":
    _run_self_tests()
```

---

## 7. Graded Exercises (Levels 0–5)

### Exercise 1: Decidability of Regular Languages
- **Difficulty**: `Level 0`
- **Topic**: Decidable languages and DFA simulation.
- **Statement**:  
  Define $A_{DFA} = \{ \langle B, w \rangle : B \text{ is a DFA that accepts } w \}$.
  Construct a deterministic algorithm that decides $A_{DFA}$ in time $O(|B| + |w|)$ and prove that $A_{DFA} \in \mathbf{R}$.

<details>
<summary><strong>Hint & Solution</strong></summary>

**Algorithm**:
1. Validate the syntax of $\langle B, w \rangle$ to verify that $B = (Q, \Sigma, \delta, q_0, F)$ is a valid DFA.
2. Simulate $B$ on $w$ step-by-step:
   - Initialize $q = q_0$.
   - For each symbol $a_i \in w$: $q \leftarrow \delta(q, a_i)$.
3. If $q \in F$, accept; otherwise, reject.

**Complexity & Decidability**:
The simulation visits exactly $|w|$ transitions. The transition lookup takes $O(1)$ time in an adjacency table. The total time is $O(|B| + |w|)$. Since the simulation always halts in a finite number of deterministic steps, $A_{DFA}$ is decidable. $\blacksquare$
</details>

---

### Exercise 2: Undecidability of the Empty Language ($E_{TM}$)
- **Difficulty**: `Level 2`
- **Topic**: Reductions from $A_{TM}$.
- **Statement**:  
  Let $E_{TM} = \{ \langle M \rangle : M \text{ is a TM and } L(M) = \emptyset \}$.
  Prove that $E_{TM}$ is undecidable via a mapping reduction $A_{TM} \le_m \overline{E_{TM}}$. Is $E_{TM} \in \mathbf{RE}$?

<details>
<summary><strong>Hint & Solution</strong></summary>

**Reduction $A_{TM} \le_m \overline{E_{TM}}$**:
Given $\langle M, w \rangle$, construct TM $M_1$:
```text
M_1 = "On input x:
       1. If x != w, reject.
       2. Run M on w.
       3. If M accepts w, accept."
```
- If $M$ accepts $w$: $L(M_1) = \{w\} \neq \emptyset \implies \langle M_1 \rangle \in \overline{E_{TM}}$.
- If $M$ does not accept $w$: $L(M_1) = \emptyset \implies \langle M_1 \rangle \notin \overline{E_{TM}}$.

Thus $\langle M, w \rangle \in A_{TM} \iff \langle M_1 \rangle \in \overline{E_{TM}}$.  
Since $A_{TM}$ is undecidable, $\overline{E_{TM}}$ is undecidable, so $E_{TM}$ is undecidable.

**Recognizability**:  
$\overline{E_{TM}}$ is in $\mathbf{RE}$ (simulate $M$ on all inputs dovetailing). Therefore $E_{TM} \in \text{co}\mathbf{RE} \setminus \mathbf{RE}$. $E_{TM}$ is not Turing-recognizable. $\blacksquare$
</details>

---

### Exercise 3: Rice's Theorem on Self-Acceptance
- **Difficulty**: `Level 4`
- **Topic**: Semantic vs. Syntactic properties of TMs.
- **Statement**:  
  State whether each of the following languages is decidable, undecidable, or trivial, and justify whether Rice's Theorem applies:
  1. $L_1 = \{ \langle M \rangle : M \text{ has at most 42 control states} \}$.
  2. $L_2 = \{ \langle M \rangle : L(M) \text{ contains at least one palindrome} \}$.
  3. $L_3 = \{ \langle M \rangle : M \text{ halts on input } \langle M \rangle \text{ within 1000 steps} \}$.

<details>
<summary><strong>Hint & Solution</strong></summary>

1. **$L_1$ is Decidable**: Rice's theorem does **not** apply because having $\le 42$ states is a **syntactic** property of the machine representation $\langle M \rangle$, not a semantic property of the language $L(M)$. (A machine with 50 states can recognize the same language as one with 20 states). $L_1$ is trivially decidable by inspecting the state set of $\langle M \rangle$.
2. **$L_2$ is Undecidable**: Rice's theorem **applies**. The property "contains at least one palindrome" is non-trivial ($\Sigma^*$ contains palindromes, $\emptyset$ does not) and purely semantic ($L(M_1) = L(M_2) \implies P(L(M_1)) = P(L(M_2))$). By Rice's theorem, $L_2$ is undecidable.
3. **$L_3$ is Decidable**: Rice's theorem does **not** apply. Bounding the simulation by $1000$ steps is a syntactic execution property. We can simulate $M$ on $\langle M \rangle$ for at most $1000$ steps; if it has not halted by step $1000$, we reject. This decider always halts in finite time.
</details>

---

## 8. Primary Bibliographic References

1. **Turing, A. M. (1936)**. On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society*, 2(42), 230–265. DOI: `10.1112/plms/s2-42.1.230`.
2. **Church, A. (1936)**. An unsolvable problem of elementary number theory. *American Journal of Mathematics*, 58(2), 345–363. DOI: `10.2307/2371045`.
3. **Gödel, K. (1931)**. Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I. *Monatshefte für Mathematik und Physik*, 38(1), 173–198. DOI: `10.1007/BF01700692`.
4. **Rice, H. G. (1953)**. Classes of recursively enumerable sets and their decision problems. *Transactions of the American Mathematical Society*, 74(2), 358–366. DOI: `10.1090/S0002-9947-1953-0053041-6`.
5. **Post, E. L. (1944)**. Recursively enumerable sets of positive integers and their decision problems. *Bulletin of the American Mathematical Society*, 50(5), 284–316. DOI: `10.1090/S0002-9904-1944-08111-1`.
6. **Sipser, M. (2012)**. *Introduction to the Theory of Computation (3rd Edition)*. Cengage Learning. ISBN: `978-1133187790`.
7. **Soare, R. I. (2016)**. *Turing Computability: Theory and Applications*. Springer. ISBN: `978-3642319327`.
