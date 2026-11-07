# Practical Project 03: Fault-Tolerant Distributed Consensus & State Machine Replication Engine

**Identifier**: `distributed-consensus-engine`  
**Paradigms**: Stage 03 Branch 07 (Raft Consensus & Leader Election) + Stage 00 (Discrete-Event Network Simulation) + Stage 01 (State Machine Invariants)  
**Standard**: AGENTS.md Rules 3, 10 & integrative-project-design Protocol  
**Language**: Pure Python 3 standard library (zero external dependencies)

---

## 1. Problem Statement & Motivation

Modern mission-critical cloud backbones, distributed databases, and container orchestrators (such as **etcd** backing Kubernetes, **CockroachDB**, and **HashiCorp Consul**) require distributed state machines that remain consistent and operational despite asynchronous message delays, packet drops, server crashes, and network partitions.

This project implements a complete, fault-tolerant distributed consensus engine adhering to the **Raft protocol** (Ongaro & Ousterhout, USENIX ATC 2014) over an asynchronous lossy network simulator.

### Core Architecture
1. **Asynchronous Lossy Network Simulator**: Enforces configurable message latencies, arbitrary packet drop probabilities, and dynamic multi-partition topologies.
2. **Raft Protocol Implementation**:
   - Dynamic role transitions: `FOLLOWER`, `CANDIDATE`, `LEADER`.
   - Randomized election timers mitigating split-vote livelocks.
   - Dual RPC interface: `RequestVote` and `AppendEntries` with log reconciliation.
   - Quorum-based commit logic requiring replication to $\lfloor N / 2 \rfloor + 1$ nodes.
3. **Replicated Key-Value State Machine**: Executes state transitions (`SET`, `DEL`) in strict log order once entries are committed.
4. **Partition Healing Engine**: Resolves divergent follower logs after asymmetric 3-vs-2 network partitions, truncating uncommitted speculative entries and achieving byte-for-byte consistency.

---

## 2. Formal Invariants Guaranteed

The consensus engine formally verifies the five foundational Raft safety invariants:

| Invariant | Formal Statement |
| :--- | :--- |
| **Election Safety** | At most one leader can be elected in a given term: $\|\{n \in V \mid \text{role}(n) = \text{LEADER} \land \text{term}(n) = t\}\| \le 1$. |
| **Leader Append-Only** | A leader never overwrites or truncates its own log entries; it only appends new entries. |
| **Log Matching Property** | If two logs contain an entry with the same index and term, then the logs are identical in all entries up through the given index. |
| **Leader Completeness** | If a log entry is committed in a given term, that entry will be present in the logs of the leaders for all higher-numbered terms. |
| **State Machine Safety** | If a server has applied a log entry at a given index to its state machine, no other server will ever apply a different log entry for the same index. |

---

## 3. Industrial Relevance & Systems Context

- **Kubernetes / etcd**: Uses Raft to replicate metadata across cluster control planes, guaranteeing linearizable key-value reads and writes.
- **CockroachDB**: Implements Multi-Raft consensus ranges to partition distributed SQL tables across geographic failure domains.
- **TiKV / TiDB**: High-performance distributed transactional database leveraging Raft state machines for ACID compliance.

---

## 4. Engineering Roles & Core Technical Skills

- **Target Engineering Roles**: Distributed Systems Architect, Storage Engine Core Engineer, Site Reliability & High-Availability Protocol Specialist.
- **Required Core Technical Skills**: State Machine Replication Invariants, Paxos/Raft Quorum Analysis, Asynchronous Network Failure Modeling, Vector Clocks & Partial Ordering, Deterministic Simulation Testing (Jepsen-style), Partition Healing Algorithms.

---

## 5. File Organization

| File | Purpose |
| :--- | :--- |
| [`consensus_engine.py`](consensus_engine.py) | Full simulated network, Raft node state machine, RPC handlers, and cluster manager. |
| [`test_consensus_engine.py`](test_consensus_engine.py) | Unit test suite validating leader election, 3-vs-2 partition healing, and safety invariants. |
| [`benchmark.py`](benchmark.py) | Scalability benchmark evaluating throughput (commits/sec) across scaling node count and packet loss rates. |

---

## 6. Execution Instructions

```bash
# Execute unit tests
python3 -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py

# Run performance benchmark
python3 workspace/projects/03-distributed-consensus/benchmark.py
```
