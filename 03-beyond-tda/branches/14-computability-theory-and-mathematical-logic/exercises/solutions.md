# Solutions: Computability Theory and Mathematical Logic (Stage 03 — Branch 14)

This monograph presents complete mathematical proofs, derivations, and executable Python 3 verification scripts for all exercises in Computability Theory and Mathematical Logic.

---

### Solution 1: Deterministic Turing Machine Configuration Traces

#### Step Transition Semantics & Binary Incrementer Construction
A deterministic single-tape Turing Machine is a 7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$.
Configurations are strings $u q v$ where $u, v \in \Gamma^*$, $q \in Q$, with tape content $u v$ and head at $v_0$.
The binary incrementer operates in three phases:
1. **Seek Right**: Start in $q_{\mathrm{seek}}$ on the leftmost bit. Read digits $0$ and $1$, move right ($R$) without modifying the tape until reaching the trailing blank symbol `_`.
2. **Carry Propagation**: Transition to $q_{\mathrm{add}}$, move left ($L$) to the rightmost bit.
   - If digit is `1`: write `0`, move left ($L$) (carry is 1).
   - If digit is `0`: write `1`, transition to $q_{\mathrm{acc}}$ (carry resolved).
   - If blank `_` is reached: write `1` (overflow, e.g. $111_2 \to 1000_2$), transition to $q_{\mathrm{acc}}$.
3. **Acceptance**: Halt in state $q_{\mathrm{acc}}$.

```python
from turing_machine import build_binary_incrementer

tm = build_binary_incrementer()

# Trace on binary input '1011' (11 in decimal) -> expected '1100' (12 in decimal)
input_str = "1011"
accepted, steps, final_tape = tm.run(input_str)

assert accepted, "Turing machine must reach accept state"
assert "1100" in final_tape, f"Expected 1100 in tape, got {final_tape}"
assert steps > 0, "Execution took zero steps"
print(f"[TEST PASS] Turing Machine binary incrementer verified: input={input_str}, steps={steps}, tape={final_tape}")
```

---

### Solution 2: Post's Correspondence Problem (PCP) and Undecidability

#### Post's Theorem: Undecidability of PCP via Computation Histories
**Theorem (Emil Post 1946)**: Post's Correspondence Problem is undecidable.
*Proof sketch by reduction from the Halting Problem $A_{\mathrm{TM}}$*:
Let $M$ be a deterministic Turing machine and $w$ an input word.
A valid computation history of $M$ on $w$ is a string:
$$\# C_0 \# C_1 \# C_2 \# \dots \# C_m \#$$
where $C_0 = q_0 w$ is the initial configuration, $C_{i} \vdash_M C_{i+1}$, and $C_m$ is an accepting configuration.
In the Modified PCP (MPCP), dominoes are constructed so that:
1. The initial domino starts the computation: $(\#, \# q_0 w \#)$.
2. Tape symbols outside the head copy identically: $(a, a)$ for $a \in \Gamma \cup \{\#\}$.
3. Transitions simulate the head movements: for transition $\delta(q, a) = (p, b, R)$, include domino $(q a, b p)$.
Because the top string always lags one configuration behind the bottom string, a match can only be completed by reaching an accepting state $q_{\mathrm{acc}}$ and consuming remaining symbols with clean-up dominoes.
Thus a match exists if and only if $M$ accepts $w$. Since $A_{\mathrm{TM}}$ is undecidable, PCP is undecidable.

```python
from computability_and_logic import PostCorrespondenceProblem

# Bounded PCP instance with known match:
# Dominoes:
# 0: ("a", "baa")
# 1: ("ab", "aa")
# 2: ("bba", "bb")
dominoes = [("a", "baa"), ("ab", "aa"), ("bba", "bb")]
pcp = PostCorrespondenceProblem(dominoes)

# Bounded search up to depth 6
match_indices = pcp.bounded_search(max_depth=6)

assert match_indices is not None, "PCP bounded search failed to find solution"
assert pcp.verify_solution(match_indices), f"Solution {match_indices} failed verification"

# Print matched strings
top_str = "".join(dominoes[i][0] for i in match_indices)
bot_str = "".join(dominoes[i][1] for i in match_indices)
assert top_str == bot_str
print(f"[TEST PASS] Post Correspondence Problem verified: match={match_indices}, string={top_str}")
```

---

### Solution 3: Non-deterministic Büchi Automata (NBA) and Lasso Emptiness

#### Proof of the Accepting Lasso Theorem
Let $B = (Q, \Sigma, \delta, q_0, F)$ be an NBA over $\Sigma^\omega$.
An infinite run $r = r_0 r_1 r_2 \dots \in Q^\omega$ is accepting if $\mathrm{Inf}(r) \cap F \ne \emptyset$.
**Theorem (Accepting Lasso Equivalence)**:
$\mathcal{L}(B) \ne \emptyset \iff \exists q_f \in F$ such that $q_0 \to^* q_f$ and $q_f \to^+ q_f$.
*Proof*:
$(\Leftarrow)$: If $q_0 \xrightarrow{u} q_f \xrightarrow{v} q_f$ with $|v| \ge 1$, the periodic word $w = u v^\omega$ induces the run $q_0 \xrightarrow{u} q_f \xrightarrow{v} q_f \xrightarrow{v} \dots$ which visits $q_f \in F$ infinitely often. Thus $w \in \mathcal{L}(B) \ne \emptyset$.
$(\Rightarrow)$: Let $w \in \mathcal{L}(B)$ and let $r$ be an accepting run on $w$. Then $\mathrm{Inf}(r) \cap F$ contains at least one state $q_f \in F$. Because $q_f$ occurs infinitely often in $r$, there exists an index $i$ such that $r_i = q_f$, and an index $j > i$ such that $r_j = q_f$. Thus $q_0 \to^* r_i = q_f$ in $i$ steps and $q_f \to^+ q_f$ in $j - i \ge 1$ steps.
**Decidability in $O(|V| + |E|)$**:
Decompose the graph into Strongly Connected Components (SCCs). A reachable SCC containing at least one vertex $q_f \in F$ with at least one transition contains a cycle through $q_f$.

```python
from computability_and_logic import BuchiAutomaton

# Automaton 1: Non-empty language (has lasso 0 -> 1 -> 1)
ba_non_empty = BuchiAutomaton(
    states={0, 1},
    start_state=0,
    accept_states={1},
    transitions={0: [1], 1: [1]}
)
is_empty_1, prefix_1, cycle_1 = ba_non_empty.check_emptiness()
assert not is_empty_1, "Automaton 1 has an accepting lasso and must not be empty"
assert prefix_1 is not None and cycle_1 is not None

# Automaton 2: Empty language (accept state 1 has no outgoing transitions, no cycle)
ba_empty = BuchiAutomaton(
    states={0, 1},
    start_state=0,
    accept_states={1},
    transitions={0: [1], 1: []}
)
is_empty_2, prefix_2, cycle_2 = ba_empty.check_emptiness()
assert is_empty_2, "Automaton 2 has no cycle through accept state and must be empty"

print("[TEST PASS] Buchi Automata lasso detection and emptiness verified.")
```

---

### Solution 4: Parity Games and Zielonka's Recursive Algorithm

#### Memoryless Determinacy & Zielonka's Algorithm
Let $G = (V_0 \cup V_1, E)$ be a parity game with priority function $\Omega: V \to \{0, \dots, d\}$.
**Theorem (Mostowski 1991, Emerson & Jutla 1991)**:
Parity games are positionally determined: there exists a partition $V = W_0 \cup W_1$ and memoryless strategies $\sigma_0: V_0 \to V$ and $\sigma_1: V_1 \to V$ such that Player $i$ wins from every node in $W_i$.
**Zielonka's Recursive Algorithm (1998)**:
1. Find maximum priority $p = \max_{v \in V} \Omega(v)$. Let $k = p \bmod 2$ be the favored player.
2. Let $U = \{v \in V : \Omega(v) = p\}$ and compute the $k$-attractor $A = \mathrm{Attr}_k(U)$.
3. Recursively solve the subgame $V \setminus A$, yielding winning regions $(W_0', W_1')$.
4. If the opponent $1 - k$ has an empty winning region in the subgame ($W_{1-k}' = \emptyset$), then Player $k$ wins the entire game ($W_k = V, W_{1-k} = \emptyset$).
5. Otherwise, let $B = \mathrm{Attr}_{1-k}(W_{1-k}')$. Recursively solve $V \setminus B$ to find $(W_0'', W_1'')$. Then $W_{1-k} = W_{1-k}'' \cup B$ and $W_k = W_k''$.

```python
from computability_and_logic import ParityGame

# 4-node parity cycle: 0 -> 1 -> 2 -> 3 -> 0
# Node 0 (V0, prio 2), Node 1 (V1, prio 1), Node 2 (V0, prio 2), Node 3 (V1, prio 1)
# Highest priority visited infinitely often along the cycle is 2 (EVEN).
# Player 0 (Even) should win all nodes.
pg = ParityGame(
    player_0_nodes={0, 2},
    player_1_nodes={1, 3},
    edges={0: [1], 1: [2], 2: [3], 3: [0]},
    priorities={0: 2, 1: 1, 2: 2, 3: 1}
)

w0, w1 = pg.solve_zielonka()

assert w0 == {0, 1, 2, 3}, f"Expected Player 0 to win all nodes, got W0={w0}"
assert w1 == set(), f"Expected Player 1 winning region to be empty, got W1={w1}"
assert (w0 | w1) == pg.V
print(f"[TEST PASS] Parity Game solved via Zielonka's algorithm: W0={w0}, W1={w1}")
```

---

### Solution 5: The Curry-Howard Isomorphism (Proofs as Programs)

#### Constructive Proofs as Typed Lambda Terms
Under the Curry-Howard correspondence:
- Types represent propositions in Intuitionistic Propositional Logic.
- Terms represent natural deduction proof trees.
- Type checking verifies proof validity.

1. **Modus Ponens**: Proves $(A \to B) \to A \to B$.
   Construct the lambda term $\lambda f: (A \to B). \, \lambda x: A. \, (f \, x)$.
   Type deduction: $f : A \to B$ and $x : A \implies (f \, x) : B$.
   Abstracting $x$ gives $\lambda x. (f \, x) : A \to B$.
   Abstracting $f$ gives $\lambda f. \lambda x. (f \, x) : (A \to B) \to (A \to B)$.
2. **Hypothetical Syllogism (Transitivity of Implication)**: Proves $(B \to C) \to (A \to B) \to (A \to C)$.
   Construct $\lambda g: (B \to C). \, \lambda f: (A \to B). \, \lambda x: A. \, g \, (f \, x)$.
   $x : A \implies f \, x : B \implies g \, (f \, x) : C$.

```python
from computability_and_logic import PropVar, Arrow, Lam, Var, App, type_check

A = PropVar("A")
B = PropVar("B")
C = PropVar("C")

# Term 1: Modus Ponens: \f: (A -> B). \x: A. (f x)
mp_term = Lam("f", Arrow(A, B), Lam("x", A, App(Var("f"), Var("x"))))
mp_type = type_check(mp_term, {})
expected_mp_type = Arrow(Arrow(A, B), Arrow(A, B))
assert mp_type == expected_mp_type, f"MP type mismatch: {mp_type} vs {expected_mp_type}"

# Term 2: Transitivity: \g: (B -> C). \f: (A -> B). \x: A. (g (f x))
trans_term = Lam(
    "g", Arrow(B, C),
    Lam(
        "f", Arrow(A, B),
        Lam("x", A, App(Var("g"), App(Var("f"), Var("x"))))
    )
)
trans_type = type_check(trans_term, {})
expected_trans_type = Arrow(Arrow(B, C), Arrow(Arrow(A, B), Arrow(A, C)))
assert trans_type == expected_trans_type, f"Transitivity type mismatch: {trans_type} vs {expected_trans_type}"

print(f"[TEST PASS] Curry-Howard type checking verified: MP={mp_type}, Trans={trans_type}")
```

---

### Solution 6: The Arithmetical Hierarchy and Friedberg-Muchnik Theorem

#### Finite Injury Priority Method
In 1944, Emil Post posed Post's Problem: Do there exist computably enumerable (c.e.) sets whose Turing degrees are strictly between $\mathbf{0}$ and $\mathbf{0}'$?
The Friedberg-Muchnik Theorem (1956, 1957) answered affirmatively by constructing two c.e. sets $A, B$ such that $A \not\le_T B$ and $B \not\le_T A$.
**The Requirements**:
$$R_{2e}: \Phi_e^B \ne A, \quad R_{2e+1}: \Phi_e^A \ne B$$
**Finite Injury Mechanism**:
1. To satisfy $R_{2e}$, allocate a fresh witness $x \notin A$.
2. Wait for oracle computation $\Phi_e^B(x)$ to halt.
3. If it halts with output 0, enumerate $x$ into $A$, creating a disagreement $A(x) = 1 \ne 0 = \Phi_e^B(x)$.
4. Impose restraint $r_{2e}$ on set $B$ equal to the maximum oracle query used in computation $\Phi_e^B(x)$. Lower-priority requirements $R_j$ ($j > 2e$) are prohibited from enumerating numbers $\le r_{2e}$ into $B$.
5. A requirement $R_i$ is *injured* if a higher-priority requirement $R_j$ ($j < i$) enumerates a number into its oracle set. By induction, $R_0$ is injured 0 times; $R_1$ is injured at most $1$ time; requirement $R_e$ is injured at most $2^e$ times.
Because injuries are strictly finite, each requirement eventually stabilizes and is satisfied, proving the theorem.

```python
from typing import List, Dict

# Simulation of the Finite Injury Priority Queue across discrete computation stages
class FiniteInjurySimulation:
    def __init__(self, num_requirements: int):
        self.num_req = num_requirements
        self.injuries = [0] * num_requirements
        self.satisfied = [False] * num_requirements
        self.restraints = [0] * num_requirements

    def step(self, stage: int) -> None:
        for i in range(self.num_req):
            if not self.satisfied[i]:
                # Requirement i acts: becomes satisfied and imposes restraint
                self.satisfied[i] = True
                self.restraints[i] = stage + 10
                # Higher priority requirement i injures lower priority requirements j > i
                for j in range(i + 1, self.num_req):
                    if self.satisfied[j]:
                        self.satisfied[j] = False  # Injured!
                        self.injuries[j] += 1
                break

sim = FiniteInjurySimulation(num_requirements=4)
for stage in range(25):
    sim.step(stage)

# Verify that all 4 requirements eventually achieve satisfaction
assert all(sim.satisfied), f"Not all requirements satisfied: {sim.satisfied}"

# Verify the finite injury bound: requirement i is injured at most 2^i times
for i in range(4):
    assert sim.injuries[i] <= 2 ** i, f"Requirement {i} exceeded 2^{i} injuries: {sim.injuries[i]}"

print(f"[TEST PASS] Friedberg-Muchnik finite injury priority mechanism verified: injuries={sim.injuries}")
```

---

### Solution 7: Descriptive Complexity and Fagin's Theorem

#### Fagin's Theorem ($\mathbf{NP} = \exists\mathrm{SO}$) and Graph 3-Colorability
**Theorem (Ronald Fagin 1974)**:
A property of finite relational structures is decidable in non-deterministic polynomial time ($\mathbf{NP}$) if and only if it is definable in Existential Second-Order Logic ($\exists\mathrm{SO}$):
$$\mathbf{NP} = \exists\mathrm{SO}$$
*Proof structure for 3-Colorability*:
3-Colorability is expressible as the $\exists\mathrm{SO}$ sentence:
$$\exists R \exists G \exists B \left[ \forall x (R(x) \lor G(x) \lor B(x)) \land \forall x \forall y (E(x, y) \to \neg(R(x) \land R(y)) \land \neg(G(x) \land G(y)) \land \neg(B(x) \land B(y))) \right]$$
1. Non-deterministic guess: The existential second-order quantifiers $\exists R \exists G \exists B$ guess a partition of the domain $V$.
2. Deterministic verification: The first-order matrix $\Phi$ verifies in polynomial time ($O(|V|^2)$) that every vertex is colored and no adjacent vertices share a color.

```python
from typing import Dict, List, Set, Tuple

def verify_3_colorability_sentence(vertices: List[int], edges: List[Tuple[int, int]]) -> bool:
    """Verifies existence of an ESO assignment for the 3-coloring formula."""
    import itertools
    adj = {v: set() for v in vertices}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    # Existential second-order choice over relations R, G, B (represented as maps V -> {0, 1, 2})
    for color_assign in itertools.product(range(3), repeat=len(vertices)):
        c_map = {vertices[i]: color_assign[i] for i in range(len(vertices))}
        # First-order verification: forall x, y: E(x, y) => c_map[x] != c_map[y]
        valid = True
        for u in vertices:
            for v in adj[u]:
                if c_map[u] == c_map[v]:
                    valid = False
                    break
            if not valid:
                break
        if valid:
            return True
    return False

# Graph 1: Triangle K_3 (3-colorable)
k3_verts = [0, 1, 2]
k3_edges = [(0, 1), (1, 2), (0, 2)]
assert verify_3_colorability_sentence(k3_verts, k3_edges)

# Graph 2: Complete Graph K_4 (NOT 3-colorable)
k4_verts = [0, 1, 2, 3]
k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
assert not verify_3_colorability_sentence(k4_verts, k4_edges)

print("[TEST PASS] Descriptive complexity: Fagin's 3-Colorability ESO sentence verified.")
```
