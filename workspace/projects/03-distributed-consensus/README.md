# Practical Project 03: Fault-Tolerant Distributed Consensus & State Machine Replication Engine

**Identifier**: `distributed-consensus-engine`  
**Project Tier**: `Intermediate`  
**Difficulty**: `Level 3`  
**Estimated Hours**: `8 hours`  
**Stage / Branch Alignment**: [Stage 03 Branch 03 — Distributed Systems & Consensus (`03-distrib`)](../../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md) × [Stage 00 — Graph Foundations (`00-graphs`)](../../../00-prerequisites/graph-foundations/README.md) × [Stage 01 — Network Flows (`01-flows`)](../../../01-core-tda/network-flows/README.md)  
**Two-Month Roadmap Subset**: `Included — Mandatory Core (Week 6; recommended_depth in 3h/day mode)`  
**Language**: Pure Python 3.10+ standard library only (zero external dependencies)

---

## 1. Problem Statement & Motivation

Mission-critical cloud coordination services, metadata control planes, and distributed transactional storage engines require **replicated state machines** that preserve linearizable state consistency despite asynchronous message delays, packet drops, server crashes, and network splits.

This project implements a deterministic simulation of the **Raft consensus protocol** (Ongaro & Ousterhout, *USENIX ATC* 2014) over an asynchronous lossy network:
1. **Asynchronous Lossy Network Simulator (`SimulatedNetwork`)**: Schedules discrete-tick `Packet` delivery with configurable `[min_delay, max_delay]`, random `drop_rate`, and symmetric/asymmetric network partitions (`set_partition()`, `heal()`).
2. **Raft Node State Machine (`RaftStateMachineNode`)**: Implements `FOLLOWER`, `CANDIDATE`, and `LEADER` roles, randomized election timeouts preventing split-vote livelocks, `RequestVote` / `AppendEntries` RPC handlers, quorum commit advancement ($\lfloor N/2 \rfloor + 1$), and `SET` / `DEL` key-value state machine application (`kv_store`).
3. **Cluster Orchestration & Invariant Auditor (`RaftConsensusCluster`)**: Drives multi-node ticks, reconciles divergent follower logs after asymmetric 3-vs-2 partition healing, and checks Raft safety invariants via `verify_safety_invariants()`.

---

## 2. Mathematical Foundations & Algorithms

The consensus engine operationalizes quorum intersection—for any two majorities $Q_1, Q_2 \subseteq V$ of size $\ge \lfloor N/2 \rfloor + 1$, $Q_1 \cap Q_2 \neq \emptyset$—and verifies the five core Raft safety invariants:

| Invariant | Formal Statement |
| :--- | :--- |
| **Election Safety** | At most one leader can be elected in any given term: $\lVert \{n \in V \mid \text{role}(n) = \text{LEADER} \land \text{term}(n) = t\} \rVert \le 1$. |
| **Leader Append-Only** | A leader never overwrites or truncates its own `LogEntry` prefix; it only appends new entries at monotonically increasing indices. |
| **Log Matching Property** | If two logs contain an entry with identical `(index, term)`, then both logs are identical across all indices $1 \dots \text{index}$. |
| **Leader Completeness** | If a `LogEntry` is committed in term $t$, that entry is present in the logs of every leader elected in terms $t' > t$ (enforced by up-to-date log checks in `RequestVote`). |
| **State Machine Safety** | Once any server applies a `LogEntry` at index $i$ to its `kv_store`, no other server applies a different command at index $i$. |

**Complexity & Message Bounds**: Each heartbeat or replication round sends $O(N)$ `AppendEntries` messages; log backtracking upon follower mismatch decrements `next_index` across divergent suffix length $\Delta$, converging in $O(\Delta)$ RTTs once connectivity is restored.

---

## 3. Evidence-Backed Real-World Relevance

| Organization / System | Engineering Domain | Documented Deployment & Verifiable Public Reference |
| :--- | :--- | :--- |
| **Cloud Native Computing Foundation / Kubernetes (`etcd`)** | Cluster Metadata & Control-Plane Store | Uses Raft consensus (`go.etcd.io/raft`) to replicate Kubernetes cluster configuration, pod scheduling state, and distributed locks with linearizable quorum reads/writes (etcd Architecture Documentation). |
| **Cockroach Labs (`CockroachDB`)** | Geo-Distributed Transactional SQL | Implements Multi-Raft consensus groups per 64 MiB key-range across failure domains so majority availability persists across single-AZ or datacenter partitions (Taft et al., *SIGMOD* 2020). |
| **HashiCorp (`Consul`) & Apache Kafka (`KRaft`)** | Service Discovery & Distributed Streaming Metadata | Employs Raft quorums for strongly consistent service catalogs (`Consul`) and ZooKeeper-free broker metadata consensus (`KIP-500` / `KRaft`). |

**Systems Engineering Trade-Offs**: Discrete-tick deterministic simulation enables reproducible Jepsen-style fault injection without thread nondeterminism, whereas production Raft engines must add persistent `fsync` write-ahead logging (WAL), snapshot log compaction, Pre-Vote extensions to stop partitioned nodes from bumping cluster terms, and ReadIndex/lease optimizations to avoid disk round-trips on linearizable reads.

**Primary Literature**:
- Ongaro, D., & Ousterhout, J. (2014). *In search of an understandable consensus algorithm*. USENIX Annual Technical Conference (*USENIX ATC* 2014), 305–319.
- Taft, R., Sharif, I., Matei, A., VanBenschoten, N., Lewis, J., Grieger, T., ... & Kimball, S. (2020). *CockroachDB: The resilient geo-distributed SQL database*. ACM *SIGMOD* 2020.

---

## 4. Testing Strategy

Automated verification in [`test_consensus_engine.py`](test_consensus_engine.py) (`TestConsensusEngine`) covers the four [`integrative-project-design`](../../../.agents/skills/integrative-project-design/SKILL.md) validation tiers:

1. **Smoke / Minimal Inputs**: `test_leader_election` boots a 5-node cluster (`drop_rate=0.0`), runs deterministic ticks via `run_until_leader(max_ticks=80)`, and asserts a single valid leader is elected.
2. **Differential / Oracle Baseline Comparison**: `test_state_machine_replication` submits sequential `SET` operations (`cluster_name="alpha"`, `max_capacity=1024`) and verifies every node's `kv_store` converges identically to sequential state-machine execution.
3. **Boundary & Pathological Cases**: `test_three_vs_two_partition_and_healing` splits a 5-node cluster into `{0, 1, 2}` (quorum 3) vs. `{3, 4}` (minority 2), verifies the majority elects/retains a leader and commits `majority_key="v_majority"` while the minority cannot commit, then calls `network.heal()` and validates full replica reconciliation. *(Recommended student extension: add deterministic tests at `drop_rate=0.15` and concurrent leader crash + re-election.)*
4. **Structural Invariants**: Every test invokes `cluster.verify_safety_invariants()`, certifying Election Safety and State Machine Safety across all simulation ticks.

```bash
python3 -B -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py -v
```

---

## 5. Benchmark Protocol

[`benchmark.py`](benchmark.py) executes `benchmark_consensus` over $N \in \{3, 5, 7\}$ nodes and packet drop rates $\{0\%, 5\%, 15\%\}$ (`num_txs=30` sequential transactions), measuring:
- **Commit Completeness**: `txs_committed` vs. `txs_submitted` across lossy networks.
- **Throughput & Overhead**: Wall-clock execution time (`s`) and simulated `commits_per_second` as quorum size $N$ scales from 3 to 7.

```bash
python3 -B workspace/projects/03-distributed-consensus/benchmark.py
```

---

## 6. Evaluation Criteria & Rubric

Passing requires **100% unit test pass rate** (`3/3` baseline tests) and a total score $\ge 80/100$:

| Criterion | Max Points | Grading Standard |
| :--- | :---: | :--- |
| **Correctness & Algorithmic Invariants** | 35 | All 5 Raft invariants maintained across elections, log replication, and 3-vs-2 partition healing; minority partition never commits; healed nodes converge byte-for-byte. |
| **Asymptotic & Empirical Scaling** | 25 | Quorum commit latency and message volume scale cleanly across $N \in \{3, 5, 7\}$ and $\{0\%, 5\%, 15\%\}$ drop rates with $30/30$ transaction completion in `benchmark.py`. |
| **Mathematical Documentation & Proofs** | 20 | Rigorous explanation of majority quorum intersection ($\lfloor N/2 \rfloor + 1$), log-matching induction invariant, and leader-completeness voting restriction. |
| **Edge Cases & Pure-Python Code Quality** | 20 | Pure Python 3.10+ stdlib only, typed `LogEntry`/`Packet` dataclasses, clean term-stepping (`term > current_term`), split-vote randomized timers, and stale-RPC rejection. |
| **Total** | **100** | **Pass threshold: $\ge 80/100$ with zero failing tests** |

---

## 7. Deliverables

- [ ] [`consensus_engine.py`](consensus_engine.py): Complete `SimulatedNetwork`, `RaftStateMachineNode`, and `RaftConsensusCluster` implementation.
- [ ] [`test_consensus_engine.py`](test_consensus_engine.py): Passing `unittest` suite covering election, KV replication, and 3-vs-2 partition healing.
- [ ] [`benchmark.py`](benchmark.py): Clean exit-0 throughput/fault-tolerance log across $N \in \{3, 5, 7\}$ and packet loss rates up to $15\%$.
- [ ] Short architectural note explaining how Raft's `last_log_term` / `last_log_index` voting rule enforces Leader Completeness without transferring logs during elections.

---

## 8. Skills Demonstrated

- **Algorithmic Skills**: State machine replication invariants, quorum intersection proofs, asynchronous network failure modeling, randomized contention avoidance (election timers).
- **Systems Engineering Skills**: Discrete-event protocol simulation, RPC framing (`RequestVote`, `AppendEntries`), deterministic fault injection (Jepsen-style partition testing), log backtracking reconciliation.
- **Related Engineering Domains**: Distributed storage engines, cloud control-plane coordination, fault-tolerant infrastructure systems.

---

## 9. Two-Month Roadmap Fit & File Organization

- **Catalog Reference**: [`docs/projects-catalog.md`](../../../docs/projects-catalog.md)
- **Two-Month Schedule Placement**: **Week 6** (`mandatory_core` in `4h`, `5h`, and `6h` scenarios; `recommended_depth` in `3h/day` adaptive catch-up mode), paired with Stage 03 Branch 03 (`03-distrib`).
- **Prerequisites**: [`00-prerequisites/graph-foundations/`](../../../00-prerequisites/graph-foundations/README.md) (`00-graphs`), [`01-core-tda/network-flows/`](../../../01-core-tda/network-flows/README.md) (`01-flows`), [`03-beyond-tda/branches/03-distributed-systems-and-consensus/`](../../../03-beyond-tda/branches/03-distributed-systems-and-consensus/README.md) (`03-distrib`).

| File | Purpose |
| :--- | :--- |
| [`consensus_engine.py`](consensus_engine.py) | Full `SimulatedNetwork`, `RaftStateMachineNode` state machine, RPC handlers, and `RaftConsensusCluster`. |
| [`test_consensus_engine.py`](test_consensus_engine.py) | Unit tests validating leader election, KV state machine replication, 3-vs-2 partition healing, and safety invariants. |
| [`benchmark.py`](benchmark.py) | Scalability benchmark evaluating throughput across $N \in \{3, 5, 7\}$ and packet loss rates $\{0\%, 5\%, 15\%\}$. |

```bash
# Execute unit tests
python3 -B -m unittest workspace/projects/03-distributed-consensus/test_consensus_engine.py -v

# Execute performance benchmark
python3 -B workspace/projects/03-distributed-consensus/benchmark.py
```
