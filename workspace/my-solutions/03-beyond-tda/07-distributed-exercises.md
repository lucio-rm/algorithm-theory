# Student Exercise Workspace: Distributed Systems & Consensus

**Branch**: Multiverse Branch 07 (`DIS`)  
**Primary Monograph**: [`07-distributed-systems-and-consensus.md`](../../../03-beyond-tda/branches/07-distributed-systems-and-consensus.md)  
**Nexus Point on Sacred Spine**: Stage 01, Topic 05 (Network Flows & Cuts)  
**Status**: In Progress  

---

## Instructions
Work through the 6 graded exercises below covering vector clocks and causal orders, Practical Byzantine Fault Tolerance (PBFT) quorum intersections, Dijkstra's token-ring self-stabilization, the Fischer-Lynch-Paterson (FLP) impossibility diamond lemma, Paxos quorum log completeness, and Nakamoto selfish mining Markov chains. Reference solutions are located in Section 6 of [`07-distributed-systems-and-consensus.md`](../../../03-beyond-tda/branches/07-distributed-systems-and-consensus.md).

---

## Exercise 1 (Level 0 — Warmup: Vector Clock Concurrency Verification)
*Topic: Causal Precedence & Logical Clocks*

### Problem Statement
Given three distributed processes $P_1, P_2, P_3$ initialized with vector clocks $(0, 0, 0)$:
1. Process $P_1$ performs internal event $a$, sends message $m_1$ to $P_2$.
2. Process $P_2$ receives $m_1$ (event $b$), performs internal event $c$, sends message $m_2$ to $P_3$.
3. Concurrently, process $P_3$ performs internal event $d$ before receiving $m_2$.
Calculate the vector clock values at each event, and formally verify whether events $c$ and $d$ are causally ordered ($c \to d$ or $d \to c$) or concurrent ($c \parallel d$).

### My Derivation & Proof Scratchpad
```markdown
[Trace vector clock increments and evaluate partial ordering condition]
```

### Self-Check Rubric
- [ ] At $a$: $V_1(a) = (1, 0, 0)$. Message $m_1$ carries $(1, 0, 0)$.
- [ ] At $b$: $V_2(b) = (\max(0, 1), 0+1, 0) = (1, 1, 0)$.
- [ ] At $c$: $V_2(c) = (1, 2, 0)$.
- [ ] At $d$: $V_3(d) = (0, 0, 1)$.
- [ ] Compare $V_2(c) = (1, 2, 0)$ and $V_3(d) = (0, 0, 1)$: $1 > 0$ but $0 < 1$. Neither dominates $\implies c \parallel d$.

---

## Exercise 2 (Level 1 — Foundational: PBFT Quorum Intersection Proof)
*Topic: Byzantine Fault Tolerance & Quorum Systems*

### Problem Statement
In a Byzantine fault-tolerant system with $N = 3f + 1$ total nodes, at most $f$ nodes may exhibit arbitrary (Byzantine) malicious behavior.
1. Why must any quorum $Q$ have size at least $2f + 1$?
2. Prove that for any two quorums $Q_1, Q_2$ of size $2f + 1$, their intersection contains at least $f + 1$ nodes.
3. Conclude that at least one node in $Q_1 \cap Q_2$ is guaranteed to be non-faulty and honest.

### My Derivation & Proof Scratchpad
```markdown
[Write out the pigeonhole intersection counting argument]
```

### Self-Check Rubric
- [ ] Availability: $N - f = (3f + 1) - f = 2f + 1$ non-faulty nodes must be sufficient to make progress.
- [ ] Size of intersection: $|Q_1 \cap Q_2| = |Q_1| + |Q_2| - |Q_1 \cup Q_2| \ge (2f+1) + (2f+1) - (3f+1) = f + 1$.
- [ ] Since at most $f$ nodes are Byzantine, $|(Q_1 \cap Q_2) \cap \text{Honest}| \ge (f + 1) - f = 1 \ge 1$.

---

## Exercise 3 (Level 2 — Application: Dijkstra Self-Stabilizing Invariant Proof)
*Topic: Self-Stabilizing Distributed Algorithms*

### Problem Statement
Consider Dijkstra's (1974) token ring of $N$ machines $\{0, \dots, N-1\}$ with state $x_i \in \{0, \dots, K-1\}$ where $K \ge N$:
- Machine 0 rule: If $x_0 = x_{N-1}$, then $x_0 \leftarrow (x_0 + 1) \pmod{K}$.
- Machine $i > 0$ rule: If $x_i \ne x_{i-1}$, then $x_i \leftarrow x_{i-1}$.
1. Define what constitutes a "token" in this ring.
2. Prove that from any arbitrary initial configuration $x \in \{0, \dots, K-1\}^N$, the system reaches a legitimate state (exactly 1 token circulating endlessly) in at most $O(N^2)$ steps.

### My Derivation & Proof Scratchpad
```markdown
[Construct potential function and prove finite monotonic convergence]
```

### Self-Check Rubric
- [ ] Machine 0 holds a token when $x_0 = x_{N-1}$; Machine $i > 0$ holds a token when $x_i \ne x_{i-1}$.
- [ ] Show that the number of tokens never increases.
- [ ] Prove that at least one machine is always enabled (no deadlock).
- [ ] Use potential function $\Phi = \sum_{i=0}^{N-1} \text{dist}(x_i, x_0)$ to bound termination to single-token trajectory.

---

## Exercise 4 (Level 3 — Analysis: The FLP Commutativity Diamond Lemma)
*Topic: Impossibility of Asynchronous Consensus*

### Problem Statement
In the Fischer-Lynch-Paterson (1985) proof of consensus impossibility:
1. Formulate the definition of a bivalent configuration vs. a univalent ($0$-valent or $1$-valent) configuration.
2. Let $C$ be a bivalent configuration. Suppose two events $e_1 = (p_1, m_1)$ and $e_2 = (p_2, m_2)$ with $p_1 \ne p_2$ are both applicable to $C$.
3. Prove the Commutativity Lemma: $e_2(e_1(C)) = e_1(e_2(C))$.
4. Show how this commutativity produces a diamond diagram that prevents an adversary from being forced out of bivalence.

### My Derivation & Proof Scratchpad
```markdown
[Prove event commutativity and trace the bivalent cycle argument]
```

### Self-Check Rubric
- [ ] Because $p_1 \ne p_2$, event $e_1$ alters only the state and message queue of $p_1$, while $e_2$ alters only $p_2$.
- [ ] Applying in either order produces identical local process states and identical pending network messages.
- [ ] Deduce that a bivalent neighbor always exists, allowing an adversary to construct an infinite non-terminating run.

---

## Exercise 5 (Level 4 — Synthesis: Paxos Quorum Log Completeness Invariant)
*Topic: Paxos & Multi-Paxos Consensus Correctness*

### Problem Statement
In the Synod / Single-Decree Paxos protocol:
- Phase 1a: Proposer sends $\operatorname{Prepare}(n)$.
- Phase 1b: Acceptors reply $\operatorname{Promise}(n, n_v, v)$ if $n > \text{min\_proposal}$.
- Phase 2a: Proposer sends $\operatorname{Accept}(n, v^*)$ where $v^*$ is the value corresponding to the highest $n_v$ reported among the promise quorum $Q_1$.
- Phase 2b: Acceptors accept $(n, v^*)$ if $n \ge \text{min\_proposal}$.
Prove by induction that if a value $v$ is chosen at proposal number $n$ (accepted by a quorum $Q_a$), then every proposal number $n' > n$ that is accepted by any quorum must propose $v^* = v$.

### My Derivation & Proof Scratchpad
```markdown
[Formulate induction on proposal number n' using quorum intersection Q_1 cap Q_a]
```

### Self-Check Rubric
- [ ] Base case $n' = n+1$: Any promise quorum $Q_1$ intersects $Q_a$ in at least one node $u \in Q_1 \cap Q_a$.
- [ ] Node $u$ has accepted $(n, v)$, so it reports $n_v \ge n$ and value $v$.
- [ ] The proposer must choose the value with maximal proposal number, which must be $v$.
- [ ] Induction step generalizes across all $n' > n$.

---

## Exercise 6 (Level 5 — Research Frontier: Nakamoto Selfish Mining Markov Chain)
*Topic: Proof-of-Work Game-Theoretic Incentive Vulnerability*

### Problem Statement
In Eyal and Sirer's (2014) selfish mining analysis:
Let $\alpha$ be the mining power fraction of a colluding selfish pool, and $1 - \alpha$ be the honest network mining power.
1. Define the state space of the Markov chain as the length difference between the selfish private branch and the public honest branch: $\{0, 0', 1, 2, \dots\}$.
2. Write the state transition probabilities governed by $\alpha$, $1-\alpha$, and the tie-breaking network propagation parameter $\gamma$.
3. Compute the stationary distribution and prove that selfish mining is strictly more profitable than honest mining whenever $\alpha > \frac{1 - \gamma}{3 - 2\gamma}$ (which evaluates to $\alpha > 0.25$ when $\gamma = 0.5$, and $\alpha > 0$ when $\gamma = 1$).

### My Derivation & Proof Scratchpad
```markdown
[Construct the transition matrix, solve for stationary probabilities, and evaluate revenue]
```

### Self-Check Rubric
- [ ] Transition from state 0 to 1 with probability $\alpha$ (private block found), to 0 with $1-\alpha$ (honest block found).
- [ ] Transition from state 1: on honest find, public fork creates state $0'$, resolved by race.
- [ ] Revenue ratio $R_{\text{pool}} = \frac{r_{\text{pool}}}{r_{\text{pool}} + r_{\text{honest}}} > \alpha$ yields the threshold inequality.
