# Sub-Branch 03.2 — Byzantine Agreement and Blockchains

> **Parent Branch**: [Distributed Systems and Consensus](../README.md)  
> **Companion Module**: [`distributed_consensus.py`](../distributed_consensus.py) (`PBFTConsensusSimulator`)  
> **Exercises**: [`problems.md`](../exercises/problems.md) | [`hints.md`](../exercises/hints.md) | [`solutions.md`](../exercises/solutions.md)

---

## 1. Plain-Language Intuition

Crash-tolerant protocols like Raft assume faulty servers simply go silent—they never lie. In adversarial environments (cross-organization ledgers, aerospace avionics, public blockchains), compromised nodes can act **Byzantine**: sending `"commit X"` to Alice while simultaneously whispering `"commit Y"` to Bob (**equivocation**)!

Surviving $f$ arbitrarily malicious traitors requires raising the replication factor from $2f + 1$ to **$n \ge 3f + 1$** nodes (so any two quorums of size $2f + 1$ intersect in at least $f + 1$ nodes—guaranteeing at least *one honest witness*!). Modern permissioned protocols (**PBFT**, **HotStuff**, **DAG-BFT**) achieve deterministic finality under partial synchrony, whereas permissionless blockchains (**Nakamoto Proof-of-Work**, **Gasper PoS**) replace fixed identities with computational work or staked capital.

---

## 2. Formal Problem Definition & Symbol Table

| Symbol | Formal Definition |
| :--- | :--- |
| $n \ge 3f + 1$ | Total replicas tolerating up to $f < n/3$ Byzantine (arbitrarily malicious) nodes. |
| $Q \subseteq \{1, \dots, n\},\, \lvert Q \rvert = 2f + 1$ | Byzantine quorum size guaranteeing $\lvert Q_1 \cap Q_2 \rvert \ge f + 1$ (at least $1$ honest node). |
| $v, s, d = H(m)$ | View number $v$, sequence number $s$, and collision-resistant hash digest $d$ in PBFT. |
| $\text{QC}$ | Quorum Certificate: threshold/aggregated signature of $2f + 1$ nodes attesting to a block/proposal. |
| $\alpha \in (0, 1/2)$ | Adversarial mining hash-power fraction in Nakamoto PoW or stake fraction in PoS. |

- **Byzantine Atomic Broadcast / BFT SMR**: Guarantees (1) *Safety* (no two honest nodes commit different values at height $s$); (2) *Liveness* (every valid client request is eventually committed post-$\text{GST}$); (3) *External Validity* (committed requests satisfy application predicate).

---

## 3. Key Theorems & Step-by-Step Proof Mechanisms

### A. Tightness of $n \ge 3f + 1$ (Pease, Shostak & Lamport, 1980; Dwork–Lynch–Stockmeyer, 1988)
**Theorem 3.1.** *In a partially synchronous (or unauthenticated asynchronous) network, no protocol can solve Byzantine Consensus for $n \le 3f$ nodes.*

*Proof (Step-by-Step Splitting Argument for $n = 3, f = 1$).*
1. Suppose for contradiction a BFT protocol $\Pi$ tolerates $f = 1$ Byzantine node among $n = 3$ nodes $\{A, B, C\}$ under partial synchrony.
2. **Run 1 ($C$ is Byzantine, $A$ and $B$ propose $0$)**: Both honest nodes $A, B$ propose $0$. Suppose the network partitions $C$ temporarily, or $C$ delays messages; by Validity, $A$ and $B$ must eventually decide **$0$** (since both honest nodes proposed $0$, regardless of $C$!).
3. **Run 2 ($A$ is Byzantine, $B$ and $C$ propose $1$)**: Symmetrically, honest $B$ and $C$ propose $1$, so by Validity they must decide **$1$** even if $A$ is silent or malicious.
4. **Run 3 (Indistinguishability — $B$ is Byzantine, $A$ proposes $0$, $C$ proposes $1$)**: Now $A$ and $C$ are honest, and $B$ is Byzantine!
   - $B$ simulates Run 1 toward $A$ (pretending to propose $0$ and isolating $C$), while simultaneously simulating Run 2 toward $C$ (pretending to propose $1$ and isolating $A$), delaying all direct messages between $A$ and $C$ until after decision (valid under unknown delay $\Delta$ in partial synchrony!).
   - Because $A$'s local view is identical to Run 1, $A$ decides **$0$**! Because $C$'s local view is identical to Run 2, $C$ decides **$1$**!
   - Honest nodes $A$ and $C$ disagree ($0 \neq 1$), contradicting Safety! Thus $n \ge 3f + 1$ is strictly necessary! $\blacksquare$

### B. PBFT Three-Phase Safety & Quorum Intersection (Castro & Liskov, 1999)
Why does PBFT need *two* all-to-all voting rounds (`Prepare` and `Commit`) after `Pre-Prepare`?
1. **Within-View Uniqueness (`Prepare`)**: Honest replica $i$ signs `PREPARE(v, s, d)` for at most one digest $d$ per $(v, s)$. If both $(v, s, d)$ and $(v, s, d')$ achieved $2f + 1$ `Prepare` certificates ($Q_1, Q_2$), their intersection satisfies:
   $$|Q_1 \cap Q_2| = |Q_1| + |Q_2| - |Q_1 \cup Q_2| \ge (2f+1) + (2f+1) - (3f+1) = f + 1.$$
   Thus at least $1$ honest node lies in $Q_1 \cap Q_2$, forcing $d = d'$!
2. **Cross-View Lock (`Commit` + View Change)**: Why isn't `Prepare` alone enough? A node could know *it* is prepared, while other nodes haven't heard enough `Prepare`s before a view change! Requiring $2f + 1$ `Commit` messages before execution ensures that in any View-Change quorum $Q_{\text{VC}}$ of size $2f + 1$, at least one honest node $h \in Q_{\text{commit}} \cap Q_{\text{VC}}$ is **already prepared** for $(v, s, d)$ and reports its `Prepare` certificate into the new view $v + 1$, locking $d$ across all future views!

---

## 4. Worked Numerical Trace

1. **PBFT Quorum Arithmetic ($n = 4, f = 1$, Quorum $= 2f + 1 = 3$)**:
   - Total nodes: $\{0, 1, 2, 3\}$; node $3$ is Byzantine.
   - Primary $0$ proposes `(v=0, s=1, d="TX1")`. Nodes $\{0, 1, 2\}$ exchange `PREPARE` ($3 = 2f+1$ quorum) and enter `PREPARED`.
   - Suppose network splits before node $2$ commits: only $\{0, 1\}$ enter `COMMITTED`? Wait: for `TX1` to actually commit at honest node $0$, node $0$ must receive $3$ `COMMIT` messages (say from $\{0, 1, 3\}$ since $3$ helps commit, or $\{0, 1, 2\}$).
   - Now suppose node $3$ equivocates and view changes to $v = 1$. Any new view-change quorum $Q_{\text{VC}}$ of size $3$ out of $\{0, 1, 2, 3\}$ must contain at least $2$ honest nodes from $\{0, 1, 2\}$—and since $\{0, 1, 2\}$ (or $\{0, 1\}$ from $\{0, 1, 3\}$) had at least $2$ honest nodes in the `Commit` quorum, $Q_{\text{VC}} \cap Q_{\text{commit}}$ contains at least **one honest node** holding the `Prepare` certificate for `"TX1"`!
2. **Eyal–Sirer Selfish Mining Threshold (2014)**:
   With zero network advantage ($\gamma = 0$), a pool controlling fraction $\alpha$ of hash power withholds a newly mined block to build a private lead; balancing expected orphaned honest blocks against lost private races yields positive extra profit iff $\alpha > \frac{1 - \gamma}{3 - 2\gamma}$ — which equals **$1/3$** for $\gamma = 0$, **$1/4$** for $\gamma = 0.5$, and **$0$** for $\gamma = 1$!

---

## 5. Complexity Comparison Table

| BFT / Blockchain Protocol | Fault Threshold | Communication per Block / Decision | Finality & Network Model |
| :--- | :--- | :--- | :--- |
| **PBFT (Castro–Liskov 1999)** | $f < n/3$ | $O(n^2)$ normal, $O(n^3)$ view change | Deterministic ($3$ phases), partial sync |
| **HotStuff (Yin et al. 2019)** | $f < n/3$ | **$O(n)$** linear (threshold sigs + star) | Deterministic ($3$-chain commit), partial sync |
| **Narwhal–Tusk / Bullshark (DAG-BFT)** | $f < n/3$ | Decoupled $O(n)$ mempool + zero-overhead DAG | High throughput ($\sim 10^5$ tx/s), async/partial sync |
| **Nakamoto PoW (Bitcoin)** | $\alpha < 1/2$ (honest), $\alpha < 1/3$ (selfish) | $O(n)$ gossip | Probabilistic ($k$-block confirmation), sync |

---

## 6. Structural Failure Modes & Python Correspondence

1. **The CAP / Safety-vs-Liveness Partition Dilemma (Ethereum Gasper / PBFT)**: Under a prolonged asynchronous partition separating $> f$ nodes, PBFT halts (preserving safety at the expense of liveness), whereas Nakamoto PoW keeps producing two competing forks (preserving liveness at the expense of temporary safety forks until partition heals!).
2. **Missing View-Change Authentication ($O(n^3)$ DoS)**: If PBFT leaders do not aggregate `Prepare` proofs via threshold signatures (as in HotStuff), forwarding $O(n)$ signed $O(n)$-sized view-change arrays yields $O(n^3)$ recovery bottlenecks.
3. **Python Implementation Walkthrough ([`distributed_consensus.py`](../distributed_consensus.py))**:
   - `PBFTConsensusSimulator`: Simulates 3-phase `Pre-Prepare`, `Prepare`, and `Commit` message rounds with equivocating Byzantine actors and verifies honest agreement across $n = 3f + 1$ replicas.

---

## 7. Connections, Readings & Sub-Branch Mastery Check

- **Stage 01/02 Links**: [`classical-consensus-and-smr`](../01-classical-consensus-and-smr/README.md) | [`succinct-arguments-and-snarks`](../../10-proof-complexity-and-verifiable-computation/03-succinct-arguments-and-snarks/README.md).
- **Verified References**: Castro & Liskov (1999, *OSDI*); Lamport, Shostak & Pease (1982, *ACM TOPLAS*); Eyal & Sirer (2014, *Financial Crypto*).
- **Mastery Check**:
  - [ ] Prove Theorem 3.1 ($n \ge 3f + 1$ impossibility for $n=3, f=1$) via the splitting indistinguishability argument.
  - [ ] Show algebraically why $|Q_1 \cap Q_2| \ge f + 1$ for $n = 3f + 1, |Q| = 2f + 1$ guarantees at least one honest witness.
  - [ ] Explain why PBFT requires *both* `Prepare` and `Commit` phases to survive view changes safely.
  - [ ] Contrast PBFT ($O(n^2)$), HotStuff ($O(n)$ linear view change), and Nakamoto probabilistic finality.
