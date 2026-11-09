# Sub-Branch 14.1: Turing Machines and Undecidability

**Parent Branch**: [`../`](../README.md) (Computability Theory and Mathematical Logic)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

What does it mean for a computational problem to be solvable? In 1936, Alan Turing introduced the abstract Turing machine model, formalizing algorithms as mechanical step-by-step state-transition devices operating on infinite tape cells. The Church-Turing Thesis states that any algorithmic procedure physically executable in the real world can be simulated by a standard Turing machine. Turing discovered that fundamental computational questions (such as whether an arbitrary program will ever halt) are impossible to decide algorithmically.

---

## 2. Mathematical Formalization

### 2.1 The Formal Turing Machine Model
A deterministic Turing Machine (DTM) is a 7-tuple:
$$M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{accept}}, q_{\text{reject}})$$
- $Q$: finite set of states.
- $\Sigma$: input alphabet (not containing blank symbol $\sqcup$).
- $\Gamma$: tape alphabet ($\Sigma \subset \Gamma, \sqcup \in \Gamma$).
- $\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$: transition function.
- $q_0 \in Q$: start state; $q_{\text{accept}}, q_{\text{reject}} \in Q$: halting accept and reject states.

### 2.2 Rice's Theorem & Mapping Reductions
A mapping reduction $A \le_m B$ is a computable function $f: \Sigma^* \to \Sigma^*$ such that $w \in A \iff f(w) \in B$.
- If $A \le_m B$ and $A$ is undecidable, then $B$ is undecidable.
- **Proof of Rice's Theorem**: Let $\mathcal{P}$ be non-trivial. Assume $\emptyset \notin \mathcal{P}$ (if $\emptyset \in \mathcal{P}$, consider the complement property). Let $M_{\text{yes}}$ be a TM with $L(M_{\text{yes}}) \in \mathcal{P}$. Reduce from $A_{\text{TM}}$: Given $\langle M, w \rangle$, construct machine $M'$ that on input $x$:
  1. Simulates $M$ on $w$.
  2. If $M$ accepts $w$, simulates $M_{\text{yes}}$ on $x$ and accepts if $M_{\text{yes}}$ accepts.
  - If $M$ accepts $w$, $L(M') = L(M_{\text{yes}}) \in \mathcal{P}$.
  - If $M$ does not accept $w$, $L(M') = \emptyset \notin \mathcal{P}$.
  - Hence $\langle M, w \rangle \in A_{\text{TM}} \iff \langle M' \rangle \in L_{\mathcal{P}}$, proving $L_{\mathcal{P}}$ is undecidable! $\blacksquare$

### 2.3 Post's Correspondence Problem (PCP)
Given a set of domino pairs $\left\{ \begin{bmatrix} t_1 \\ b_1 \end{bmatrix}, \dots, \begin{bmatrix} t_k \\ b_k \end{bmatrix} \right\}$, find a sequence of indices $i_1, \dots, i_m$ such that:
$$t_{i_1} t_{i_2} \dots t_{i_m} = b_{i_1} b_{i_2} \dots b_{i_m}$$
PCP is undecidable via reduction from the valid computation history of a Turing machine, establishing undecidability of CFG ambiguity and matrix mortality.

---

## 3. Enterprise Applications

- **Software Analysis Limitations**: Providing the formal mathematical boundaries proving why anti-virus scanners can never detect all malware, and why static profilers can never detect all deadlocks.
