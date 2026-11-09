# Distributed Systems & Consensus — Standardized Exercise Set (`problems.md`)

**Branch**: `03-beyond-tda/branches/03-distributed-systems-and-consensus`  
**Companion Implementation**: `../distributed_consensus.py`  
**Distribution**: Exactly 7 problems across the 7-tier pedagogical scale (`Level 0`: 1, `Level 1`: 1, `Level 2`: 1, `Level 3`: 1, `Level 4`: 1, `Level 5`: 1, `Level 6`: 1).  
**Instructions**: Attempt each problem independently and record your derivations in `workspace/my-solutions/03-beyond-tda/` before consulting [`hints.md`](hints.md) and [`solutions.md`](solutions.md).

---

## Level 0 — Foundational Mechanics & Traces (1 Problem)

### Exercise 1: Vector Clock Partial Order and Concurrency Verification
- **Difficulty**: `Level 0`
- **Problem Focus**: Trace vector clock updates for three communicating processes, proving causal precedence and detecting concurrent events.
- **Audit Criteria**: Fidge-Mattern tick/merge rule execution, strict happens-before relation $V(e) < V(e')$, and concurrency condition $V(e) \parallel V(e')$.
- **Statement**:
  Let $P = \{P_1, P_2, P_3\}$ be three distributed processes initialized with vector clock $(0, 0, 0)$.
  Trace the following sequence of events:
  1. $e_1^1$: $P_1$ performs an internal event.
  2. $e_1^2$: $P_1$ sends message $m_1$ to $P_2$.
  3. $e_2^1$: $P_2$ receives message $m_1$.
  4. $e_3^1$: $P_3$ performs an internal event.
  5. $e_2^2$: $P_2$ sends message $m_2$ to $P_3$.
  6. $e_3^2$: $P_3$ receives message $m_2$.
  Compute the vector timestamp for all six events, determine whether $e_1^1 \to e_3^2$ holds, and determine whether $e_1^2$ and $e_3^1$ are causally concurrent ($e_1^2 \parallel e_3^1$).

---

## Level 1 — Standard Baseline Implementation (1 Problem)

### Exercise 2: Raft Leader Election and Log Matching Invariant
- **Difficulty**: `Level 1`
- **Problem Focus**: Implement the core state transitions of the Raft consensus protocol (Ongaro & Ousterhout 2014) and prove the Log Matching Property.
- **Audit Criteria**: Term increments, majority vote collection ($> N/2$), leader heartbeat propagation, and inductive log matching invariant.
- **Statement**:
  In a Raft cluster of $N = 5$ nodes:
  1. State the conditions under which a candidate node transitions to leader in term $T$.
  2. Prove the **Log Matching Property**: if two logs contain an entry with the same index and term, then the logs are identical in all entries up through the given index.
  3. Write a Python simulator verifying leader election under a simulated network partition separating 2 nodes from 3 nodes.

---

## Level 2 — Core Algorithmic Design (1 Problem)

### Exercise 3: Practical Byzantine Fault Tolerance (PBFT) Three-Phase Commit
- **Difficulty**: `Level 2`
- **Problem Focus**: Model the 3-phase commit protocol (Pre-Prepare, Prepare, Commit) of Castro and Liskov (1999) and prove safety with up to $f$ Byzantine nodes when $N \ge 3f + 1$.
- **Audit Criteria**: Quorum intersection of size $2f + 1$, proof that no two non-faulty nodes commit different values in the same view, and Python simulation with Byzantine node injections.
- **Statement**:
  Let $N = 3f + 1$ nodes participate in PBFT to order client requests in view $v$ with sequence number $n$:
  1. Define the Pre-Prepare, Prepare, and Commit message formats and the condition for node $i$ to become *prepared* and *committed-local*.
  2. Prove that if node $i$ is committed-local on $(m, v, n)$, no non-faulty node $j$ can commit a different message $m' \ne m$ in view $v$ with sequence number $n$.
  3. Explain why $N \ge 3f + 1$ is strictly necessary in an asynchronous network with Byzantine faults.

---

## Level 3 — Intermediate Synthesis (1 Problem)

### Exercise 4: Dijkstra's K-State Self-Stabilizing Token Ring
- **Difficulty**: `Level 3`
- **Problem Focus**: Implement Dijkstra's (1974) self-stabilizing token ring on an oriented ring network of $N$ machines with $K \ge N$ states, proving convergence from arbitrary corrupt states.
- **Audit Criteria**: Machine 0 update rule $x_0 \leftarrow (x_0 + 1) \bmod K$ if $x_0 = x_{N-1}$; machine $i > 0$ rule $x_i \leftarrow x_{i-1}$ if $x_i \ne x_{i-1}$; convergence potential function; proof of finite step convergence.
- **Statement**:
  Consider an oriented ring of $N$ machines numbered $0, 1, \dots, N-1$ with states $x_i \in \{0, 1, \dots, K-1\}$ where $K \ge N$. Machine $i$ can read its own state and its predecessor's state ($x_{i-1}$ for $i > 0$, and $x_{N-1}$ for machine 0).
  1. Define when machine $i$ possesses a token (is privileged to execute an action).
  2. Prove that in every state, at least one machine is privileged (liveness / deadlock-freedom).
  3. Prove that from any arbitrary, possibly corrupted initial configuration $x \in \{0, \dots, K-1\}^N$, the ring self-stabilizes to a configuration with exactly one privileged machine within $O(N^2)$ transitions.

---

## Level 4 — Advanced Hardness & Complexity (1 Problem)

### Exercise 5: FLP Impossibility and Paxos Consensus Safety Invariant
- **Difficulty**: `Level 4`
- **Problem Focus**: Analyze the Fischer-Lynch-Paterson (1985) impossibility theorem for asynchronous consensus with 1 unannounced crash, and derive the Paxos synod safety invariant.
- **Audit Criteria**: Bivalent vs univalent configurations, existence of critical bivalent step, Paxos ballot numbering, and quorum intersection proof.
- **Statement**:
  In an asynchronous distributed message-passing system:
  1. State the FLP Theorem (1985) and outline the topological proof of the existence of an infinite run maintaining bivalence under a single crash fault.
  2. Formulate the Paxos Synod protocol (Lamport 1998): Phase 1 (Prepare / Promise) and Phase 2 (Accept / Accepted).
  3. Prove the **Paxos Consistency Invariant**: if a value $v$ is chosen at ballot $b$, then any proposal accepted at higher ballot $b' > b$ must have value $v$.

---

## Level 5 — Doctoral Research Preparation (1 Problem)

### Exercise 6: Nakamoto Consensus & Longest-Chain Rule Stochastic Analysis
- **Difficulty**: `Level 5`
- **Problem Focus**: Derive the exact double-spending attack success probability in Proof-of-Work Nakamoto consensus as a Poisson race (Satoshi Nakamoto 2008, Garay et al. 2015).
- **Audit Criteria**: Honest vs attacker mining rates $\alpha, \beta$, confirmation depth $z$, Poisson arrival of blocks, gambler's ruin probability, and threshold confirmation depth.
- **Statement**:
  Honest miners produce blocks at Poisson rate $\lambda(1 - \alpha)$, while a Byzantine attacker produces blocks at Poisson rate $\lambda \alpha$, with $\alpha < 0.5$. The transaction is confirmed after $z$ honest blocks.
  1. Formulate the probability that the attacker catches up after falling $k$ blocks behind using the Gambler's Ruin formula $(\alpha / (1 - \alpha))^k$.
  2. Derive Nakamoto's closed-form double-spending success probability:
     $$P(z, \alpha) = 1 - \sum_{k=0}^{z-1} \frac{\lambda_z^k e^{-\lambda_z}}{k!} \left(1 - \left(\frac{\alpha}{1 - \alpha}\right)^{z - k}\right) \quad \text{where } \lambda_z = z \frac{\alpha}{1 - \alpha}$$
  3. Write a Python simulator evaluating $P(z, \alpha)$ for $\alpha = 0.3$ and finding the minimum confirmation depth $z$ such that $P(z, \alpha) < 0.001$.

---

## Level 6 — Frontier Research Challenge (1 Problem)

### Exercise 7: Asynchronous Byzantine Agreement Optimal Message Complexity
- **Difficulty**: `Level 6`
- **Problem Focus**: Analyze the open frontier between the Dolev-Reischuk $\Omega(n^2)$ communication complexity lower bound and sub-exponential round complexity for Asynchronous Byzantine Agreement (ABA) without trusted setups.
- **Audit Criteria**: Dolev-Reischuk lower bound proof sketch, Ben-Or (1983) exponential rounds $O(2^n)$, Bracha (1984), and modern frontier protocols (Abraham et al. 2019, Cohen et al. 2021).
- **Statement**:
  In Asynchronous Byzantine Agreement (ABA) with $n$ nodes and $f < n/3$ Byzantine faults:
  1. State the Dolev-Reischuk (1985) theorem: any deterministic or randomized Byzantine agreement protocol requires $\Omega(n^2)$ message bits in the worst case.
  2. Explain why Ben-Or's (1983) randomized ABA algorithm requires $O(2^n)$ rounds in expectation, and how common coin protocols (e.g. Canetti-Rabin 1993) achieve expected $O(1)$ rounds using trusted setup / threshold signatures.
  3. Detail the open research challenge: achieving both optimal $O(n^2)$ message complexity and polynomial round complexity in pure asynchrony without trusted common coins or public key infrastructure (PKI).
  4. Implement a Ben-Or coin-flip consensus simulation in Python verifying agreement on a 4-node cluster with 1 crash fault.
