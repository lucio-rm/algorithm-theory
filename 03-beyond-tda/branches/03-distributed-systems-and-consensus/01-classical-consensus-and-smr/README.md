# Sub-Branch 03.1: Classical Consensus and State Machine Replication

**Parent Branch**: [`../`](../README.md) (Distributed Systems, Fault Tolerance & Consensus)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

In crash-fault-tolerant distributed systems, nodes are subject to halting failures (fail-stop), while the network is partially synchronous (messages eventually arrive within an unknown bound $\Delta$). **State Machine Replication (SMR)** ensures that multiple replica servers execute the exact same sequence of state-transition commands, guaranteeing external consistency (linearizability) despite node crashes.

---

## 2. Mathematical Formalization

### 2.1 The Paxos Synod Protocol
Paxos operates across distinct ballot numbers $b \in \mathbb{N}$:
1. **Phase 1a (Prepare)**: Proposer chooses ballot number $b$ and broadcasts $\text{Prepare}(b)$ to a majority quorum of acceptors.
2. **Phase 1b (Promise)**: If an acceptor receives $\text{Prepare}(b)$ with $b > \text{max\_ballot}$, it replies $\text{Promise}(b, v_{\text{prev}}, b_{\text{prev}})$ and promises never to accept ballots $< b$.
3. **Phase 2a (Accept)**: Once the proposer receives promises from a majority quorum $Q_1$, it sets $v$ to the value with the highest ballot number among received promises (or its own proposal if none exist), and broadcasts $\text{Accept}(b, v)$.
4. **Phase 2b (Accepted)**: If an acceptor receives $\text{Accept}(b, v)$ with $b \ge \text{max\_ballot}$, it accepts $(b, v)$ and notifies learners.

**Theorem (Paxos Quorum Intersection Invariant).** Any two majorities $Q_1, Q_2 \subset \{1, \dots, n\}$ intersect in at least one node: $|Q_1 \cap Q_2| \ge 1$. Consequently, any accepted value in ballot $b$ is known to every majority in subsequent ballots $b' > b$, guaranteeing agreement across all time.

### 2.2 Raft Consensus Algorithm
Raft decomposes SMR into three independent subproblems:
1. **Leader Election**: Randomized election timers prevent split votes; candidate must have an up-to-date log to win a majority.
2. **Log Replication**: Leader appends client commands and enforces the Log Matching Invariant.
3. **Safety**: A leader never overwrites or truncates its own log; committed entries are guaranteed to be present in all future leaders' logs.

---

## 3. Enterprise Applications

- **etcd (Kubernetes)**: Distributed consistent key-value store using Raft for cluster configuration.
- **ZooKeeper (Apache)**: Zab protocol providing atomic broadcast and hierarchical namespace synchronization for big-data pipelines (Kafka, Hadoop).
