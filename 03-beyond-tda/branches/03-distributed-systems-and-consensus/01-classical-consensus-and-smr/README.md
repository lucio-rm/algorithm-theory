# Sub-Branch 03.1 — Classical Consensus and State Machine Replication

> **Parent Branch**: [Distributed Systems and Consensus](../README.md)  
> **Companion Module**: [`distributed_consensus.py`](../distributed_consensus.py) (`VectorClock`, `RaftNode`, `RaftClusterSimulator`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Suppose five database replicas must stay completely identical while clients fire concurrent writes and servers crash or lose network packets unpredictably. If two leaders commit conflicting writes simultaneously ("split brain"), data corrupts silently. Yet if a protocol waits for *all* five servers before answering, a single crashed machine freezes the entire cluster forever!

**State Machine Replication (SMR)** via **Paxos** and **Raft** navigates this exact tension using **intersecting majorities (quorums)**: in a cluster of $n = 2f + 1$ nodes, any majority of $f + 1$ nodes can make progress when up to $f$ nodes crash—and because *every* pair of majorities must share at least one overlapping node, no new leader can ever forget a value already committed by an old leader. Meanwhile, **FLP Impossibility (1985)** proves that in a purely asynchronous network, no deterministic protocol can guarantee both safety and liveness against even *one* crash failure—forcing real systems into partial synchrony or randomization.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $n = 2f + 1$ | Total replicas tolerating up to $f < n/2$ crash-stop (fail-stop) faults. |
| $Q \subseteq \{1, \dots, n\}$ | Majority quorum of size $\lvert Q \rvert \ge \lfloor n/2 \rfloor + 1 = f + 1$. |
| $b \in \mathbb{N}$ | Monotonically increasing Paxos ballot (or Raft term) number, uniquely owned by one proposer. |
| $\text{GST}, \Delta$ | Global Stabilization Time and unknown message-delay bound in **partial synchrony**. |
| $VC_i \in \mathbb{N}^n$ | Lamport / Mattern vector clock of process $i$ capturing exact causal partial order ($a \to b \iff VC(a) < VC(b)$). |

- **Consensus Specification**: (1) *Agreement* (no two non-faulty processes decide different values); (2) *Validity* (decided value was proposed by some process); (3) *Termination* (every non-faulty process eventually decides, under partial synchrony post-$\text{GST}$).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Paxos Safety Invariant via Quorum Intersection (Lamport, 1998)
Recall Paxos Phase 1 (`Prepare(b)` $\to$ `Promise(b, b_acc, v_acc)`) and Phase 2 (`Accept(b, v)` $\to$ `Accepted(b, v)`):
- Proposer $P$ at ballot $b$ chooses $v$ as the $v_{\text{acc}}$ associated with the **highest** ballot number $b_{\text{acc}}$ returned in its Phase-1b quorum $Q_1$ (choosing freely only if all promises report $\bot$).
- Acceptor $a$ promises never to accept any ballot $< b$ and accepts $(b, v)$ only if $b \ge \text{max\_ballot}_a$.

**Theorem 3.1 (Paxos Agreement Invariant).** *If a value $v^*$ is chosen (accepted by a majority quorum $Q^*$) at ballot $b^*$, then for **every** ballot $b \ge b^*$, any value proposed in Phase 2a of ballot $b$ must equal $v^*$.*

*Proof (Step-by-Step by Strong Induction on $b \ge b^*$).*
1. **Base Case ($b = b^*$)**: Ballot numbers are uniquely assigned to proposers, so at most one value $v^*$ can be proposed in ballot $b^*$.
2. **Inductive Step ($b > b^*$)**: Assume every ballot $b'$ with $b^* \le b' < b$ that reaches Phase 2a proposes only $v^*$. Suppose a proposer at ballot $b$ collects `Promise` messages from a majority quorum $Q_1$.
3. Because $|Q^*| \ge \lfloor n/2 \rfloor + 1$ and $|Q_1| \ge \lfloor n/2 \rfloor + 1$, Pigeonhole Principle forces $|Q^* \cap Q_1| \ge 1$: there exists at least one common acceptor $a \in Q^* \cap Q_1$.
4. Acceptor $a$ accepted $(b^*, v^*)$ in ballot $b^* < b$. Did $a$ send its `Promise(b)` **before** or **after** accepting $(b^*, v^*)$?
   - It could *not* have promised $b$ before accepting $(b^*, v^*)$, because promising $b > b^*$ sets $\text{max\_ballot}_a \ge b > b^*$, which permanently blocks $a$ from accepting $b^*$!
   - Hence $a$ sent its `Promise(b)` *after* accepting $(b^*, v^*)$, so $a$'s reported highest accepted ballot satisfies $b_{\text{acc}} \ge b^*$.
5. Taking the maximum accepted ballot $b_{\max}$ across all promises in $Q_1$ therefore yields $b^* \le b_{\max} < b$. By the inductive hypothesis applied to ballot $b_{\max}$, the value proposed in $b_{\max}$ was $v^*$, forcing proposer $b$ to adopt $v = v^*$! $\blacksquare$

### B. FLP Impossibility Sketch (Fischer, Lynch & Paterson, *J. ACM* 1985)
In a fully asynchronous system with $f = 1$ crash, every deterministic consensus protocol has an infinite non-terminating execution:
1. Show there exists an initial configuration that is **bivalent** (both $0$ and $1$ are still reachable depending on message order).
2. From any bivalent configuration $C$, prove that some event $e = (p, m)$ preserves bivalence—otherwise, if two single-step events $e, e'$ led to $0$-valent and $1$-valent states on disjoint processes, commuting them yields a contradiction; if they touch the same process $p$, crashing $p$ shows $e'$ alone would decide both $0$ and $1$, contradiction!
3. Scheduling all pending messages fairly while always stepping into bivalent successors creates an infinite indecisive run!

---

## 4. Worked Numerical Trace

Trace **Paxos Safety Across Split Leaders** on $n = 5$ acceptors $\{A_1, \dots, A_5\}$ (quorum size $3$):
1. **Ballot $b = 1$**: Proposer $P_1$ sends `Prepare(1)` to $\{A_1, A_2, A_3\}$, gets empty promises, and sends `Accept(1, "X")` to $\{A_1, A_2, A_3\}$. All three accept `(1, "X")` — value **`"X"` is now committed**! (Assume $A_1, A_2$ temporarily crash or partition.)
2. **Ballot $b = 2$**: Proposer $P_2$ wakes up wanting to propose `"Y"`. It sends `Prepare(2)` and reaches majority quorum $Q_1 = \{A_3, A_4, A_5\}$:
   - $A_4, A_5$ reply `Promise(2, None)`.
   - $A_3$ (in $Q^* \cap Q_1$!) replies `Promise(2, b_acc=1, v_acc="X")`!
3. **Forced Adoption**: $P_2$ inspects the highest returned ballot ($b_{\text{acc}} = 1 > \text{None}$), **discards `"Y"`**, and must broadcast `Accept(2, "X")`! Both $A_4$ and $A_5$ now learn and accept `"X"`, preserving agreement!

*Raft Election Restriction Equivalent*: In Raft, a candidate can only win an election if its log is at least as up-to-date (`(lastLogTerm, lastLogIndex)`) as a majority of nodes—guaranteeing by quorum intersection that any committed entry already resides in the winner's log without ever pulling missing entries backward!

---

## 5. Complexity Comparison Table

| Protocol / Theorem | Fault Model | Message Complexity (Normal / View Change) | Consistency / Liveness |
| :--- | :--- | :--- | :--- |
| **Single-Decree / Multi-Paxos** | Crash $f < n/2$ | $O(n)$ steady-state ($1$ RTT) | Linearizable; live post-$\text{GST}$ |
| **Raft SMR (Ongaro–Ousterhout 2014)** | Crash $f < n/2$ | $O(n)$ appendEntries ($1$ RTT) | Leader completeness + log matching |
| **FLP Theorem (1985)** | Async, $f = 1$ crash | No deterministic protocol halts | Forces partial synchrony or Ben-Or randomization |
| **Vector Clocks** | Async causal tracking | $O(n)$ metadata per message | Exact $e_1 \to e_2 \iff VC(e_1) < VC(e_2)$ |

---

## 6. Structural Failure Modes & Python Correspondence

1. **Paxos Dueling Proposers (Livelock)**: Without randomized timeouts or stable leader leases, $P_1$ and $P_2$ can endlessly preempt each other (`Prepare(1)` $\to$ `Prepare(2)` $\to$ `Prepare(3)` $\dots$) before Phase 2 finishes, honoring safety yet violating liveness!
2. **Raft Figure-8 Old-Term Commit Bug**: A Raft leader must **never** mark entries from a *previous* term as committed merely by counting replicas; it may only commit by counting replicas on an entry from its *current* term (which indirectly commits all prior entries via the Log Matching Property).
3. **Python Implementation Walkthrough ([`distributed_consensus.py`](../distributed_consensus.py))**:
   - `VectorClock`: Implements vector timestamp increments, component-wise max merges, and causal happens-before / concurrency checks.
   - `RaftNode`, `RaftClusterSimulator`: Simulates Raft terms, elections, log replication, and network partition healing.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`graph-foundations`](../../../../00-prerequisites/graph-foundations/README.md) | [`randomized-algorithms`](../../../../01-core-tda/randomized-algorithms/README.md).
- **Verified References**: Lamport (1998, *ACM TOCS* — Part-Time Parliament); Ongaro & Ousterhout (2014, *USENIX ATC* — Raft); Herlihy & Shavit (1999, DOI `10.1145/331524.331529`).
- **Mastery Check**:
  - [ ] Prove the Paxos Agreement Invariant by strong induction on ballot number $b \ge b^*$.
  - [ ] Explain why FLP Impossibility does not contradict Paxos or Raft (partial synchrony) or Ben-Or (randomization).
  - [ ] Explain why a Raft leader cannot directly commit log entries from previous terms by replica counting alone.
  - [ ] Verify $e_1 \to e_2 \iff VC(e_1) < VC(e_2)$ on a 3-process spacetime message diagram.
