# Exercises: Computability Theory and Mathematical Logic (Stage 03 — Branch 14)

Welcome to the exercise suite for **Computability Theory and Mathematical Logic**. This curriculum covers Turing machines and undecidability, Post's Correspondence Problem, $\omega$-automata and lasso emptiness, Parity games and Zielonka's algorithm, Curry-Howard constructive proof checking, the Arithmetical Hierarchy and Friedberg-Muchnik finite injury priority method, and Fagin's descriptive complexity theorem.

---

### Exercise 1 (Level 0 - Intuitive Introduction): Deterministic Turing Machine Configuration Traces
A deterministic single-tape Turing Machine is a 7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ where $\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$.
A configuration is represented by string $u q v$ where $u, v \in \Gamma^*$ and $q \in Q$ (tape content $u v$ with the read/write head scanning the first character of $v$).
1. Formulate the single-step transition relation $\vdash_M$ between configurations.
2. Construct a deterministic Turing machine that computes the binary successor function $f(w) = w + 1$ on strings in $\{0, 1\}^*$ represented in binary.
3. Trace the machine's execution on input `"1011"`, verifying that the head advances to the rightmost bit, propagates the carry leftward, and halts in state $q_{\mathrm{acc}}$ with tape `"1100"`.

---

### Exercise 2 (Level 1 - Formal Foundations): Post's Correspondence Problem (PCP) and Undecidability
Let $P = \{(u_1, v_1), (u_2, v_2), \dots, (u_k, v_k)\}$ be a finite set of domino pairs over alphabet $\Sigma$, where $u_i, v_i \in \Sigma^+$.
A match is a non-empty sequence of indices $i_1, i_2, \dots, i_m \in \{1, \dots, k\}$ such that:
$$u_{i_1} u_{i_2} \dots u_{i_m} = v_{i_1} v_{i_2} \dots v_{i_m}$$
1. Formulate Post's 1946 undecidability theorem: prove that determining whether an arbitrary instance of PCP has a match is undecidable by reducing from the Halting Problem $A_{\mathrm{TM}}$ via valid computation histories.
2. Explain the role of the Modified Post Correspondence Problem (MPCP) where the match must start with index 1.
3. Implement `PostCorrespondenceProblem` with bounded search, and verify match existence on a decidable bounded instance.

---

### Exercise 3 (Level 2 - Theoretical Analysis): Non-deterministic Büchi Automata (NBA) and Lasso Emptiness
A Non-deterministic Büchi Automaton (NBA) over infinite words $\Sigma^\omega$ is a 5-tuple $B = (Q, \Sigma, \delta, q_0, F)$.
An infinite run $r = r_0 r_1 r_2 \dots \in Q^\omega$ on word $w = a_0 a_1 \dots$ is accepting if:
$$\mathrm{Inf}(r) \cap F \ne \emptyset$$
where $\mathrm{Inf}(r) = \{q \in Q : q \text{ appears infinitely often in } r\}$.
1. Prove the Lasso Theorem: the language $\mathcal{L}(B) \subseteq \Sigma^\omega$ is non-empty if and only if there exists an accepting "lasso" run of the form:
   $$q_0 \xrightarrow{u} q_f \xrightarrow{v} q_f$$
   where $q_f \in F$, $u \in \Sigma^*$, and $v \in \Sigma^+$ ($q_f$ is reachable from $q_0$ and belongs to a cycle of length $\ge 1$).
2. Formulate Tarjan's Strongly Connected Components (SCC) emptiness algorithm and prove that NBA emptiness is decidable in linear time $O(|V| + |E|)$.
3. Implement `BuchiAutomaton` and verify lasso detection on non-empty and empty $\omega$-automata.

---

### Exercise 4 (Level 3 - Algorithmic Implementation): Parity Games and Zielonka's Recursive Algorithm
A Parity Game is played on a directed graph $G = (V_0 \cup V_1, E)$ partitioned between Player 0 (Even) and Player 1 (Odd), equipped with a priority function $\Omega: V \to \{0, 1, \dots, d\}$.
An infinite play $\pi = v_0 v_1 v_2 \dots$ is won by Player 0 if $\limsup_{t \to \infty} \Omega(v_t)$ is even, and by Player 1 if it is odd.
1. State the Memoryless Determinacy Theorem: there exists a partition $V = W_0 \cup W_1$ and memoryless winning strategies $\sigma_0: V_0 \to V$ and $\sigma_1: V_1 \to V$.
2. Formulate Zielonka's (1998) recursive algorithm using $i$-Attractors $\mathrm{Attr}_i(U)$.
3. Implement `ParityGame` and compute the exact winning regions $(W_0, W_1)$ on a non-trivial benchmark game.

---

### Exercise 5 (Level 4 - Practical / Applied): The Curry-Howard Isomorphism (Proofs as Programs)
The Curry-Howard correspondence establishes a deep isomorphism between constructive intuitionistic logic and typed functional programming:
$$\text{Propositions} \Longleftrightarrow \text{Types}, \quad \text{Proofs} \Longleftrightarrow \text{Programs}, \quad \text{Simplification / Cut Elimination} \Longleftrightarrow \beta\text{-Reduction}$$
1. Formulate the typing rules of the Simply Typed Lambda Calculus ($\lambda^\to$):
   - Variable: $\frac{x : A \in \Gamma}{\Gamma \vdash x : A}$
   - Abstraction (Implication Introduction): $\frac{\Gamma, x : A \vdash t : B}{\Gamma \vdash \lambda x. t : A \to B}$
   - Application (Implication Elimination / Modus Ponens): $\frac{\Gamma \vdash t : A \to B \quad \Gamma \vdash u : A}{\Gamma \vdash t \, u : B}$
2. Construct pure typed lambda terms proving:
   - Identity: $A \to A$
   - Modus Ponens: $(A \to B) \to A \to B$
   - Hypothetical Syllogism (Transitivity): $(B \to C) \to (A \to B) \to (A \to C)$
3. Verify these proof terms using `type_check`.

---

### Exercise 6 (Level 5 - Research Frontier & Rigorous Proofs): The Arithmetical Hierarchy and Friedberg-Muchnik Theorem
In computability theory, Kleene's Arithmetical Hierarchy classifies sets of natural numbers by quantifier alternations in first-order arithmetic:
$$\Sigma_0^0 = \Pi_0^0 = \Delta_1^0 (\text{Computable}), \quad \Sigma_1^0 (\text{Computably Enumerable / c.e.}), \quad \Pi_1^0 (\text{Co-c.e.})$$
Two sets $A, B \subseteq \mathbb{N}$ have incomparable Turing degrees if $A \not\le_T B$ and $B \not\le_T A$.
1. Formulate Post's Problem (1944): Do there exist c.e. sets that are neither computable ($\Delta_1^0$) nor Turing complete ($\equiv_T \emptyset'$)?
2. State the Friedberg-Muchnik Theorem (1956/1957): there exist c.e. sets $A$ and $B$ such that $A \not\le_T B$ and $B \not\le_T A$.
3. Formulate the Finite Injury Priority Method: explain the requirements $R_{2e}: \Phi_e^B \ne A$ and $R_{2e+1}: \Phi_e^A \ne B$, define the restraint function, and prove that each requirement $R_e$ is injured at most $2^e$ times, guaranteeing eventual satisfaction.

---

### Exercise 7 (Level 6 - Frontier Research Challenge): Descriptive Complexity and Fagin's Theorem
Descriptive Complexity (Immerman 1999) characterizes computational complexity classes by the expressive power of formal logics on finite structures without referring to machine models.
1. Formulate Fagin's Theorem (1974): A property of finite structures is decidable in $\mathbf{NP}$ if and only if it is expressible in Existential Second-Order Logic ($\exists\mathrm{SO}$):
   $$\mathbf{NP} = \exists\mathrm{SO}$$
2. Show how 3-Colorability of a graph is expressed as an $\exists\mathrm{SO}$ sentence $\exists R \exists G \exists B \, \Phi$ where $\Phi$ is first-order.
3. Explain the Immerman-Vardi Theorem: on ordered finite structures, Least Fixed Point logic captures polynomial time ($\mathbf{P} = \mathrm{FO}(\mathrm{LFP})$).
4. Survey the premier open problem in descriptive complexity: the search for a logic capturing $\mathbf{P}$ on arbitrary (unordered) finite structures, and why the existence of such a logic would decouple $\mathbf{P} \overset{?}{=} \mathbf{NP}$ from machine-dependent representations.
