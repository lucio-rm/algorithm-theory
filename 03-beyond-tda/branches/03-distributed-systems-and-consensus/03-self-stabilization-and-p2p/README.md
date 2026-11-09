# Sub-Branch 03.3: Self-Stabilization and Peer-to-Peer Networks

**Parent Branch**: [`../`](../README.md) (Distributed Systems, Fault Tolerance & Consensus)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

**Self-stabilization** (introduced by Edsger W. Dijkstra in 1974) is a non-masking fault-tolerance paradigm where a distributed system, starting from *any arbitrary illegitimate initial state* (caused by memory corruption, transient partition, or reboot), is guaranteed to converge to a legitimate state within a finite number of transition steps and remain legitimate thereafter.

Peer-to-peer (P2P) systems scale decentralization to millions of dynamic nodes without centralized coordination, utilizing distributed hash tables (DHTs) and conflict-free replicated data structures.

---

## 2. Mathematical Formalization

### 2.1 Dijkstra's Self-Stabilizing Token Ring
Consider $n$ processes labeled $0, 1, \dots, n-1$ arranged in a directed ring. Each process maintains an integer state $x_i \in \{0, 1, \dots, K-1\}$ where $K \ge n$.
- **Process 0 Rule**: If $x_0 = x_{n-1}$, then $x_0 \leftarrow (x_0 + 1) \bmod K$.
- **Process $i > 0$ Rule**: If $x_i \ne x_{i-1}$, then $x_i \leftarrow x_{i-1}$.

**Theorem (Dijkstra 1974).** Starting from any arbitrary assignment of states $(x_0, \dots, x_{n-1}) \in \{0, \dots, K-1\}^n$, the system converges in at most $O(n^2)$ state transitions to a legitimate state containing exactly one privilege (token), and thereafter maintains token circulation indefinitely.

### 2.2 Distributed Hash Tables (DHTs): Chord & Kademlia
- **Chord ($O(\log N)$ routing)**: Nodes and keys are mapped to a 1D circular identifier space modulo $2^m$. Each node maintains a *finger table* of size $m$, where entry $k$ points to the successor of $id + 2^{k-1}$. Lookups take $O(\log N)$ hops with high probability.
- **Kademlia ($XOR$ metric)**: Distance between identifiers $x$ and $y$ is defined as $d(x, y) = x \oplus y$. Routing uses $k$-buckets based on shared prefix lengths.

### 2.3 Conflict-Free Replicated Data Types (CRDTs)
A State-based CRDT (CvRDT) models replica states as elements of a bounded **join-semilattice** $(S, \sqcup, \le)$:
- Partial order: $a \le b$ indicates state $b$ subsumes state $a$.
- Least upper bound (join): $a \sqcup b$ is commutative, associative, and idempotent ($a \sqcup a = a$).
- **Theorem (Shapiro et al. 2011).** Replicas exchanging states and merging via $s \leftarrow s \sqcup s_{\text{remote}}$ are guaranteed to achieve Strong Eventual Consistency ($\text{SEC}$) without central coordination.

---

## 3. Enterprise Applications

- **BitTorrent / IPFS (InterPlanetary File System)**: Content-addressed peer-to-peer file distribution utilizing Kademlia DHTs.
- **Apple Notes / Figma**: Collaborative real-time editing engines powered by CRDTs ensuring local zero-latency updates and provably conflict-free merges.
