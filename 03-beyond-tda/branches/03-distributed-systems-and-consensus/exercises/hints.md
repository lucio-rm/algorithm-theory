# Distributed Systems & Consensus — Pedagogical Hints (`hints.md`)

**Branch**: `03-beyond-tda/branches/03-distributed-systems-and-consensus`  
**Problem Set**: [`problems.md`](problems.md)  
**Instructions**: Attempt problems independently first. If stuck, consult Tier 1 for conceptual direction. If still stuck, consult Tier 2 for structural decomposition. Use Tier 3 only when you need algebraic or algorithmic specifics.

---

## Hints for Exercise 1: Vector Clock Partial Order and Concurrency Verification
- **Tier 1 (Conceptual Clue)**: Vector clocks increment the local entry on an internal or send event. On a receive event, the process takes the element-wise maximum over all clock entries, then increments its own entry.
- **Tier 2 (Structural / Decomposition Clue)**: Event $a$ causally precedes event $b$ ($a \to b$) if and only if $V(a)[k] \le V(b)[k]$ for all processes $k$, with at least one strict inequality. Two events are concurrent ($a \parallel b$) if neither dominates the other across all components.
- **Tier 3 (Algorithmic / Analytical Clue)**: Trace through the events: $e_1^1 = (1, 0, 0)$, $e_1^2 = (2, 0, 0)$. Message $m_1$ carries $(2, 0, 0)$. When $P_2$ receives $m_1$, its clock becomes $(\max(0, 2), \max(0, 0)+1, \max(0, 0)) = (2, 1, 0)$. Follow this rule for $P_3$.

---

## Hints for Exercise 2: Raft Leader Election and Log Matching Invariant
- **Tier 1 (Conceptual Clue)**: A candidate becomes leader in Raft by receiving votes from a strict majority of nodes ($\lfloor N/2 \rfloor + 1$). Because any two majorities intersect in at least one node, at most one leader can be elected per term.
- **Tier 2 (Structural / Decomposition Clue)**: For the Log Matching Invariant, prove it by induction on the log index. Base case: index 0 (empty). For index $k$: the AppendEntries RPC enforces that a follower accepts entry $k$ with term $T$ only if its log already contains entry $k-1$ with the term specified by the leader.
- **Tier 3 (Algorithmic / Analytical Clue)**: Under a partition of 5 nodes into $\{N_0, N_1\}$ and $\{N_2, N_3, N_4\}$, the majority partition has 3 nodes. Any candidate in the minority partition receives at most 2 votes ($2 < 3$), so it can never win an election or commit entries.

---

## Hints for Exercise 3: Practical Byzantine Fault Tolerance (PBFT) Three-Phase Commit
- **Tier 1 (Conceptual Clue)**: In PBFT, the primary proposes in Pre-Prepare. Nodes validate and exchange Prepare messages. Once a node collects $2f$ matching Prepares (forming a prepared certificate of $2f+1$ including Pre-Prepare), it sends Commit.
- **Tier 2 (Structural / Decomposition Clue)**: Quorum size is $2f + 1$ out of $3f + 1$. Any two quorums $Q_1, Q_2$ of size $2f + 1$ intersect in at least $(2f + 1) + (2f + 1) - (3f + 1) = f + 1$ nodes.
- **Tier 3 (Algorithmic / Analytical Clue)**: Since there are at most $f$ Byzantine nodes in the system, any intersection of size $f + 1$ must contain at least one non-faulty node. A non-faulty node never sends conflicting Prepare or Commit messages for the same view and sequence number.

---

## Hints for Exercise 4: Dijkstra's K-State Self-Stabilizing Token Ring
- **Tier 1 (Conceptual Clue)**: Machine 0 acts as the pacemaker: it changes state when its state matches its predecessor ($x_0 = x_{N-1}$). Machine $i > 0$ copies its predecessor's state ($x_i \leftarrow x_{i-1}$) whenever $x_i \ne x_{i-1}$.
- **Tier 2 (Structural / Decomposition Clue)**: A token is privileged to move when a rule is enabled. If all machines have identical state ($x_0 = x_1 = \dots = x_{N-1}$), only Machine 0 is enabled, so exactly one token exists.
- **Tier 3 (Algorithmic / Analytical Clue)**: Count the number of missing values from $\{0, \dots, K-1\}$ in the ring. Because $K \ge N$, by the Pigeonhole Principle there is always at least one state value absent from the ring. This absent value cannot be created by machines $1 \dots N-1$, guaranteeing convergence.

---

## Hints for Exercise 5: FLP Impossibility and Paxos Consensus Safety Invariant
- **Tier 1 (Conceptual Clue)**: A configuration is bivalent if both 0 and 1 are reachable outcomes from it. FLP proves that starting from an initial bivalent state, there is always an event that preserves bivalence indefinitely if message delivery delays are unbounded.
- **Tier 2 (Structural / Decomposition Clue)**: In Paxos, acceptors promise never to accept proposals with ballot less than $b$. When responding to Prepare($b$), they report the highest-numbered proposal they have already accepted.
- **Tier 3 (Algorithmic / Analytical Clue)**: Quorum intersection ensures that the proposer's quorum $Q_1$ for ballot $b'$ and the accepting quorum $Q_2$ for ballot $b$ share at least one node $a \in Q_1 \cap Q_2$. Node $a$ must have informed the proposer of ballot $b'$ about value $v$, forcing the proposer to choose $v$.

---

## Hints for Exercise 6: Nakamoto Consensus & Longest-Chain Rule Stochastic Analysis
- **Tier 1 (Conceptual Clue)**: While the honest network mines $z$ blocks, the attacker mines a random number of blocks $k$ following a Poisson distribution with mean $\lambda_z = z \frac{\alpha}{1 - \alpha}$.
- **Tier 2 (Structural / Decomposition Clue)**: If $k > z$, the attacker has already overtaken the chain (probability 1). If $k \le z$, the attacker is $z - k$ blocks behind. The probability of catching up in the random walk is $(\frac{\alpha}{1 - \alpha})^{z - k}$.
- **Tier 3 (Algorithmic / Analytical Clue)**: Implement the sum: $\sum_{k=0}^{z-1} \frac{\lambda_z^k e^{-\lambda_z}}{k!} [1 - (\frac{\alpha}{1-\alpha})^{z-k}]$, subtract from 1 to obtain attack success probability. For $\alpha = 0.3$, search $z \ge 1$ until $P(z) < 0.001$.

---

## Hints for Exercise 7: Asynchronous Byzantine Agreement Optimal Message Complexity
- **Tier 1 (Conceptual Clue)**: In pure asynchrony, no process can distinguish a slow message from a crashed sender. Dolev-Reischuk proves an information-theoretic lower bound: $\Omega(n^2)$ messages are required because every node must learn about other nodes' inputs.
- **Tier 2 (Structural / Decomposition Clue)**: Ben-Or's algorithm operates in rounds with 2 phases: proposal and coin flip. If no super-majority is observed, nodes flip a local random coin. The probability that all $n$ nodes flip the same coin is $(1/2)^n$, leading to $O(2^n)$ expected rounds.
- **Tier 3 (Algorithmic / Analytical Clue)**: In the Ben-Or simulator, each round processes Phase 1 (gather proposals) and Phase 2 (decide or coin flip). For $n=4, f=1$, simulate rounds until all non-faulty nodes agree on the same bit.
