# Hints: Computability Theory and Mathematical Logic (Stage 03 — Branch 14)

---

### Exercise 1: Deterministic Turing Machine Configuration Traces
- **Hint 1 (Structural Insight)**: The binary incrementer starts scanning from left to right to locate the blank symbol at the end of the input string.
- **Hint 2 (Carry Propagation)**: Move left from the rightmost digit: if the bit is `1`, overwrite it with `0` and continue moving left (carry = 1). If the bit is `0`, overwrite it with `1`, switch to clean return mode, and halt. If a blank is reached, write `1` (overflow bit, e.g. $111 + 1 = 1000$) and halt.
- **Hint 3 (State Transition Table)**: Use states `q_seek` (advance right), `q_add` (carry propagation moving left), and `q_acc` (accept).

---

### Exercise 2: Post's Correspondence Problem (PCP) and Undecidability
- **Hint 1 (Structural Insight)**: A valid computation history of a Turing machine $M$ on input $w$ is a sequence of configurations $C_0 \# C_1 \# \dots \# C_k \#$ where each $C_{i+1}$ follows from $C_i$ by $\delta_M$.
- **Hint 2 (PCP Encoding)**: Top strings encode $C_i$ while bottom strings lag one step behind and generate $C_{i+1}$. A match exists if and only if the machine reaches an accepting configuration.
- **Hint 3 (Bounded Search)**: Use breadth-first search on partial strings $(top, bottom)$. Prune branches where neither $top$ is a prefix of $bottom$ nor $bottom$ is a prefix of $top$.

---

### Exercise 3: Non-deterministic Büchi Automata (NBA) and Lasso Emptiness
- **Hint 1 (Structural Insight)**: Because the state set $Q$ is finite, any infinite accepting run $r$ must visit at least one state in $F$ infinitely often. By the Pigeonhole Principle, $r$ must repeat some accepting state $q_f \in F$.
- **Hint 2 (Cycle Detection)**: A state $q_f$ can be visited infinitely often if and only if: (1) $q_f$ is reachable from start state $q_0$, and (2) $q_f$ can reach itself via a directed cycle of length $\ge 1$.
- **Hint 3 (Linear-Time Complexity)**: Decompose the transition graph into Strongly Connected Components (SCCs). $\mathcal{L}(B) \ne \emptyset$ if and only if there exists an SCC reachable from $q_0$ that contains an accepting state and has at least one edge.

---

### Exercise 4: Parity Games and Zielonka's Recursive Algorithm
- **Hint 1 (Structural Insight)**: The attractor $\mathrm{Attr}_i(U)$ consists of all nodes from which Player $i$ can guarantee reaching $U$, regardless of the opponent's strategy.
- **Hint 2 (Attractor Backward Step)**: If $v \in V_i$, $v \in \mathrm{Attr}_i(U)$ if ANY edge from $v$ enters $\mathrm{Attr}_i(U)$. If $v \in V_{1-i}$, $v \in \mathrm{Attr}_i(U)$ only if ALL edges from $v$ enter $\mathrm{Attr}_i(U)$.
- **Hint 3 (Zielonka Recursion)**: Let $p = \max_{v \in V} \Omega(v)$ and $k = p \bmod 2$. Compute $A = \mathrm{Attr}_k(\{v : \Omega(v) = p\})$. Recursively solve the subgame $V \setminus A$. If Player $1-k$ has no winning nodes in the subgame, Player $k$ wins the entire game.

---

### Exercise 5: The Curry-Howard Isomorphism (Proofs as Programs)
- **Hint 1 (Structural Insight)**: Implication introduction corresponds to lambda abstraction $\lambda x. t$. Implication elimination (Modus Ponens) corresponds to function application $t \, u$.
- **Hint 2 (Modus Ponens Term)**: To prove $(A \to B) \to A \to B$, construct $\lambda f. \lambda x. (f \, x)$ where $f : A \to B$ and $x : A$.
- **Hint 3 (Transitivity Term)**: To prove $(B \to C) \to (A \to B) \to (A \to C)$, construct $\lambda g. \lambda f. \lambda x. g \, (f \, x)$ where $g : B \to C$, $f : A \to B$, and $x : A$.

---

### Exercise 6: The Arithmetical Hierarchy and Friedberg-Muchnik Theorem
- **Hint 1 (Structural Insight)**: To ensure $A \not\le_T B$, requirement $R_{2e}$ must ensure $\Phi_e^B \ne A$. We pick a witness $x$, keep $x \notin A$, and wait for oracle Turing machine $\Phi_e^B(x)$ to halt.
- **Hint 2 (Restraint and Restraint Invalidation)**: If $\Phi_e^B(x)$ halts with output 0, we enumerate $x$ into $A$ to create disagreement, and impose restraint $r(2e)$ on $B$ to prevent lower-priority requirements from modifying the oracle queries used by $\Phi_e^B(x)$.
- **Hint 3 (Finite Injury)**: A requirement $R_i$ can only be injured by higher-priority requirements $R_j$ with $j < i$. By induction, each $R_i$ is injured at most $2^i$ times and eventually acts permanently without further injury.

---

### Exercise 7: Descriptive Complexity and Fagin's Theorem
- **Hint 1 (Structural Insight)**: In $\exists\mathrm{SO}$, one can quantify existentially over relations (sets of tuples). For 3-coloring, quantify over three unary predicates $R, G, B$ representing vertex colors.
- **Hint 2 (First-Order Sentence)**: The FO formula $\Phi$ asserts: (1) every vertex has at least one color: $\forall x (R(x) \lor G(x) \lor B(x))$, and (2) no two adjacent vertices share the same color: $\forall x \forall y (E(x, y) \to \neg(R(x) \land R(y)) \land \dots)$.
- **Hint 3 (Fagin's Equivalence)**: Guessing the relation corresponds to non-deterministic choice ($\mathbf{NP}$), while verifying the first-order sentence over the finite structure runs in polynomial time.
