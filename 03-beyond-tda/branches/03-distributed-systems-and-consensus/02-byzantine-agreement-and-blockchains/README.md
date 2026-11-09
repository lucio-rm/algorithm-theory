# Sub-Branch 03.2: Byzantine Agreement and Blockchains

**Parent Branch**: [`../`](../README.md) (Distributed Systems, Fault Tolerance & Consensus)  
**Status**: Core Multiverse Discipline

---

## 1. Motivation and Problem Formulation

In a Byzantine fault model, faulty nodes can exhibit arbitrary, coordinated, and actively adversarial behavior—including sending conflicting messages to different peers, fabricating data, or colluding. Byzantine Agreement protocols guarantee safety (agreement and validity) and liveness in hostile networks.

---

## 2. Mathematical Formalization

### 2.1 Practical Byzantine Fault Tolerance (PBFT)
Castro and Liskov (1999) designed PBFT to operate in partially synchronous networks with $n \ge 3f + 1$ nodes:
1. **Pre-Prepare**: Primary node broadcasts $\langle \text{PRE-PREPARE}, v, n, d \rangle$ with digest $d = H(m)$.
2. **Prepare**: Each backup validates and broadcasts $\langle \text{PREPARE}, v, n, d, i \rangle$. A node is *prepared* once it accumulates $2f + 1$ matching prepare messages.
3. **Commit**: Nodes broadcast $\langle \text{COMMIT}, v, n, d, i \rangle$. Once $2f + 1$ commit messages are verified, the request is executed and output returned to client.

**Theorem (PBFT Quorum Intersection).** In a system of $n = 3f + 1$ nodes, any two quorums of size $2f + 1$ intersect in at least $f + 1$ nodes. Since at most $f$ nodes are Byzantine, at least one honest node is present in the intersection of both quorums, preventing equivocation.

### 2.2 Permissionless Consensus & Nakamoto Proof-of-Work
In open permissionless systems without static identities, Sybil attacks are prevented by tying voting power to computational work (hash rate).
- Block creation is modeled as a Poisson process with parameter $\lambda$.
- The **Longest-Chain Rule** dictates that honest miners extend the chain with the greatest cumulative proof of work.
- **Selfish Mining Threshold (Eyal & Sirer 2014)**: A mining pool controlling $> 25\%$ (or up to $33\%$ with network propagation advantage) can earn disproportionate rewards by strategically withholding blocks, violating naive incentive compatibility.

---

## 3. Enterprise Applications

- **Ethereum (Proof-of-Stake & Gasper)**: Combining Casper FFG finality gadget with LMD-GHOST fork-choice rule securing over $\$300\text{B}$ in digital asset consensus.
- **Financial Settlement Networks (Hyperledger Fabric / Tendermint)**: Enterprise consortium blockchains processing real-time cross-border settlements with immediate finality.
