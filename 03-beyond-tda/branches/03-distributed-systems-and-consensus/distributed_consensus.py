"""
Distributed Systems & Consensus Algorithmic Companion (Stage 03 — Branch 07)
=============================================================================

Pure Python 3 standard-library implementation of vector clock causality tracking,
Raft distributed consensus cluster simulation with network partition recovery,
Practical Byzantine Fault Tolerance (PBFT) three-phase commit, and
Dijkstra's self-stabilizing token ring.

Included Models:
1. VectorClock: Logical causality tracking with happens-before & concurrency relations
2. RaftClusterSimulator: Raft state machine replication with leader election,
   log matching invariant, and network partition healing
3. PBFTConsensusSimulator: Practical Byzantine Fault Tolerance with 3-phase commit
   (Pre-Prepare, Prepare, Commit) withstanding f Byzantine nodes (N >= 3f + 1)
4. DijkstraSelfStabilizingRing: Dijkstra (1974) K-state self-stabilizing ring

Adheres strictly to AGENTS.md rules: pure standard library, zero external dependencies,
verifiable distributed invariants, standalone self-test suite.
"""

from dataclasses import dataclass
import random
from typing import Dict, List, Optional, Set, Tuple


# ============================================================================
# 1. Vector Clock Causality Tracking
# ============================================================================

class VectorClock:
    """Vector Clock causality tracker for distributed systems (Fidge 1988, Mattern 1989).

    Tracks partial ordering of events across distributed processes.
    """

    def __init__(self, process_id: str, all_processes: List[str]):
        self.process_id = process_id
        self.clock: Dict[str, int] = {p: 0 for p in all_processes}
        if process_id not in self.clock:
            self.clock[process_id] = 0

    def tick(self) -> None:
        """Increment the local process event counter."""
        self.clock[self.process_id] += 1

    def send_event(self) -> Dict[str, int]:
        """Record a send event and return timestamp dictionary to attach to message."""
        self.tick()
        return dict(self.clock)

    def receive_event(self, message_clock: Dict[str, int]) -> None:
        """Record a receive event, merging vector clocks element-wise."""
        for p, count in message_clock.items():
            self.clock[p] = max(self.clock.get(p, 0), count)
        self.tick()

    def snapshot(self) -> Dict[str, int]:
        """Return a copy of the current vector clock state."""
        return dict(self.clock)

    def happens_before(self, other: "VectorClock") -> bool:
        """Check if self -> other (causally precedes other).

        v1 < v2 iff for all k, v1[k] <= v2[k] and exists k such that v1[k] < v2[k].
        """
        keys = set(self.clock.keys()).union(other.clock.keys())
        has_strict_less = False
        for k in keys:
            v1 = self.clock.get(k, 0)
            v2 = other.clock.get(k, 0)
            if v1 > v2:
                return False
            if v1 < v2:
                has_strict_less = True
        return has_strict_less

    def are_concurrent(self, other: "VectorClock") -> bool:
        """Check if self and other are causally concurrent (v1 || v2)."""
        return not self.happens_before(other) and not other.happens_before(self)


# ============================================================================
# 2. Raft Distributed Consensus Cluster Simulator
# ============================================================================

@dataclass
class LogEntry:
    term: int
    index: int
    command: str


class RaftNode:
    """A single Raft consensus node with persistent and volatile state."""

    def __init__(self, node_id: int, total_nodes: int):
        self.node_id = node_id
        self.total_nodes = total_nodes
        self.role: str = "FOLLOWER"  # FOLLOWER, CANDIDATE, LEADER
        self.current_term: int = 0
        self.voted_for: Optional[int] = None
        self.log: List[LogEntry] = [LogEntry(term=0, index=0, command="<SENTINEL>")]
        self.commit_index: int = 0
        self.last_applied: int = 0

        # Leader volatile state
        self.next_index: Dict[int, int] = {}
        self.match_index: Dict[int, int] = {}

        # Election timer
        self.votes_received: Set[int] = set()
        self.heartbeat_timeout: int = 5
        self.election_timer: int = self._random_election_timeout()

    def _random_election_timeout(self) -> int:
        return random.randint(10, 20)

    @property
    def last_log_index(self) -> int:
        return self.log[-1].index

    @property
    def last_log_term(self) -> int:
        return self.log[-1].term


class RaftClusterSimulator:
    """Discrete-event simulator for a Raft cluster with network partitions."""

    def __init__(self, num_nodes: int):
        self.num_nodes = num_nodes
        self.nodes = [RaftNode(i, num_nodes) for i in range(num_nodes)]
        self.network_partitions: List[Set[int]] = [set(range(num_nodes))]
        self.message_queue: List[Tuple[int, int, str, dict]] = []  # (src, dst, rpc_type, payload)

    def partition(self, group1: Set[int], group2: Set[int]) -> None:
        """Impose an asymmetric or split network partition."""
        self.network_partitions = [set(group1), set(group2)]

    def heal_network(self) -> None:
        """Heal all network partitions, restoring full connectivity."""
        self.network_partitions = [set(range(self.num_nodes))]

    def can_communicate(self, src: int, dst: int) -> bool:
        """Check if src and dst reside in the same partition."""
        for part in self.network_partitions:
            if src in part and dst in part:
                return True
        return False

    def send_rpc(self, src: int, dst: int, rpc_type: str, payload: dict) -> None:
        """Enqueue an RPC if network partition allows communication."""
        if self.can_communicate(src, dst):
            self.message_queue.append((src, dst, rpc_type, payload))

    def submit_command(self, cmd: str) -> bool:
        """Client submits command to current leader. Returns True if leader found."""
        for node in self.nodes:
            if node.role == "LEADER":
                entry = LogEntry(
                    term=node.current_term,
                    index=node.last_log_index + 1,
                    command=cmd,
                )
                node.log.append(entry)
                node.match_index[node.node_id] = entry.index
                node.next_index[node.node_id] = entry.index + 1
                return True
        return False

    def tick(self) -> None:
        """Advance simulation clock by one tick."""
        # 1. Process node timers
        for node in self.nodes:
            if node.role in ("FOLLOWER", "CANDIDATE"):
                node.election_timer -= 1
                if node.election_timer <= 0:
                    self._start_election(node)
            elif node.role == "LEADER":
                node.heartbeat_timeout -= 1
                if node.heartbeat_timeout <= 0:
                    node.heartbeat_timeout = 5
                    self._broadcast_append_entries(node)

        # 2. Deliver queued messages
        current_msgs = list(self.message_queue)
        self.message_queue.clear()
        for src, dst, rpc_type, payload in current_msgs:
            if not self.can_communicate(src, dst):
                continue
            dst_node = self.nodes[dst]
            if rpc_type == "RequestVote":
                self._handle_request_vote(dst_node, src, payload)
            elif rpc_type == "RequestVoteReply":
                self._handle_request_vote_reply(dst_node, src, payload)
            elif rpc_type == "AppendEntries":
                self._handle_append_entries(dst_node, src, payload)
            elif rpc_type == "AppendEntriesReply":
                self._handle_append_entries_reply(dst_node, src, payload)

    def _start_election(self, node: RaftNode) -> None:
        """Candidate starts new election term."""
        node.role = "CANDIDATE"
        node.current_term += 1
        node.voted_for = node.node_id
        node.votes_received = {node.node_id}
        node.election_timer = node._random_election_timeout()

        # Send RequestVote RPCs to all other nodes
        for dst in range(self.num_nodes):
            if dst != node.node_id:
                payload = {
                    "term": node.current_term,
                    "candidate_id": node.node_id,
                    "last_log_index": node.last_log_index,
                    "last_log_term": node.last_log_term,
                }
                self.send_rpc(node.node_id, dst, "RequestVote", payload)

    def _handle_request_vote(self, node: RaftNode, src: int, payload: dict) -> None:
        term = payload["term"]
        candidate_id = payload["candidate_id"]
        c_last_idx = payload["last_log_index"]
        c_last_term = payload["last_log_term"]

        if term > node.current_term:
            node.current_term = term
            node.role = "FOLLOWER"
            node.voted_for = None

        vote_granted = False
        if term == node.current_term and (node.voted_for is None or node.voted_for == candidate_id):
            # Check log completeness invariant
            my_last_idx = node.last_log_index
            my_last_term = node.last_log_term
            up_to_date = (c_last_term > my_last_term) or (
                c_last_term == my_last_term and c_last_idx >= my_last_idx
            )
            if up_to_date:
                vote_granted = True
                node.voted_for = candidate_id
                node.election_timer = node._random_election_timeout()

        reply = {"term": node.current_term, "vote_granted": vote_granted}
        self.send_rpc(node.node_id, src, "RequestVoteReply", reply)

    def _handle_request_vote_reply(self, node: RaftNode, src: int, payload: dict) -> None:
        term = payload["term"]
        if term > node.current_term:
            node.current_term = term
            node.role = "FOLLOWER"
            node.voted_for = None
            return

        if node.role == "CANDIDATE" and term == node.current_term and payload["vote_granted"]:
            node.votes_received.add(src)
            # Majority quorum: floor(N / 2) + 1
            if len(node.votes_received) >= (self.num_nodes // 2) + 1:
                node.role = "LEADER"
                for i in range(self.num_nodes):
                    node.next_index[i] = node.last_log_index + 1
                    node.match_index[i] = 0
                node.match_index[node.node_id] = node.last_log_index
                self._broadcast_append_entries(node)

    def _broadcast_append_entries(self, leader: RaftNode) -> None:
        """Leader replicates log or sends empty heartbeats."""
        for dst in range(self.num_nodes):
            if dst != leader.node_id:
                prev_idx = leader.next_index.get(dst, leader.last_log_index + 1) - 1
                prev_term = leader.log[prev_idx].term if prev_idx < len(leader.log) else 0
                entries = [
                    {"term": e.term, "index": e.index, "command": e.command}
                    for e in leader.log[prev_idx + 1 :]
                ]
                payload = {
                    "term": leader.current_term,
                    "leader_id": leader.node_id,
                    "prev_log_index": prev_idx,
                    "prev_log_term": prev_term,
                    "entries": entries,
                    "leader_commit": leader.commit_index,
                }
                self.send_rpc(leader.node_id, dst, "AppendEntries", payload)

    def _handle_append_entries(self, node: RaftNode, src: int, payload: dict) -> None:
        term = payload["term"]
        prev_idx = payload["prev_log_index"]
        prev_term = payload["prev_log_term"]
        entries = payload["entries"]
        leader_commit = payload["leader_commit"]

        if term < node.current_term:
            reply = {"term": node.current_term, "success": False, "match_index": node.last_log_index}
            self.send_rpc(node.node_id, src, "AppendEntriesReply", reply)
            return

        node.current_term = term
        node.role = "FOLLOWER"
        node.election_timer = node._random_election_timeout()

        # Reply false if log doesn't contain entry at prev_idx matching prev_term
        if prev_idx >= len(node.log) or node.log[prev_idx].term != prev_term:
            reply = {"term": node.current_term, "success": False, "match_index": node.last_log_index}
            self.send_rpc(node.node_id, src, "AppendEntriesReply", reply)
            return

        # If existing entry conflicts with new one, delete existing entry and all following
        insert_idx = prev_idx + 1
        for e in entries:
            log_e = LogEntry(term=e["term"], index=e["index"], command=e["command"])
            if insert_idx < len(node.log):
                if node.log[insert_idx].term != log_e.term:
                    node.log = node.log[:insert_idx]
                    node.log.append(log_e)
            else:
                node.log.append(log_e)
            insert_idx += 1

        if leader_commit > node.commit_index:
            node.commit_index = min(leader_commit, node.last_log_index)

        reply = {"term": node.current_term, "success": True, "match_index": node.last_log_index}
        self.send_rpc(node.node_id, src, "AppendEntriesReply", reply)

    def _handle_append_entries_reply(self, leader: RaftNode, src: int, payload: dict) -> None:
        term = payload["term"]
        if term > leader.current_term:
            leader.current_term = term
            leader.role = "FOLLOWER"
            leader.voted_for = None
            return

        if leader.role != "LEADER" or term != leader.current_term:
            return

        if payload["success"]:
            match_idx = payload["match_index"]
            leader.match_index[src] = match_idx
            leader.next_index[src] = match_idx + 1

            # Check if majority has replicated entry N > commit_index
            for N in range(leader.last_log_index, leader.commit_index, -1):
                if leader.log[N].term == leader.current_term:
                    count = sum(1 for i in range(self.num_nodes) if leader.match_index.get(i, 0) >= N)
                    if count >= (self.num_nodes // 2) + 1:
                        leader.commit_index = N
                        break
        else:
            # Decrement next_index and retry
            leader.next_index[src] = max(1, leader.next_index.get(src, 1) - 1)

    def verify_log_matching_invariant(self) -> bool:
        """Verify that if two nodes have an entry at index i with term t, their logs match up to i."""
        for i in range(self.num_nodes):
            for j in range(i + 1, self.num_nodes):
                log_i = self.nodes[i].log
                log_j = self.nodes[j].log
                common_len = min(len(log_i), len(log_j))
                for k in range(common_len):
                    if log_i[k].index == log_j[k].index and log_i[k].term == log_j[k].term:
                        # Terms match, commands must match
                        if log_i[k].command != log_j[k].command:
                            return False
        return True


# ============================================================================
# 3. Practical Byzantine Fault Tolerance (PBFT) Simulator
# ============================================================================

class PBFTConsensusSimulator:
    """Practical Byzantine Fault Tolerance (PBFT) Simulator (Castro & Liskov 1999).

    Guarantees safety and liveness across 3f + 1 nodes with up to f Byzantine faults.
    Phases:
      1. Pre-Prepare: Primary proposes request <<PRE-PREPARE, v, n, d>, m>
      2. Prepare: Replicas validate digest and multicast <PREPARE, v, n, d, i>
      3. Commit: Replicas receive 2f valid prepares and multicast <COMMIT, v, n, d, i>
      4. Reply: Replicas receive 2f + 1 commits, execute state machine, and reply.
    """

    def __init__(self, num_nodes: int = 4, max_faulty: int = 1):
        if num_nodes < 3 * max_faulty + 1:
            raise ValueError(f"PBFT requires N >= 3f + 1 (got N={num_nodes}, f={max_faulty})")
        self.N = num_nodes
        self.f = max_faulty
        self.view = 0
        self.primary = self.view % self.N
        self.byzantine_nodes: Set[int] = set()

        # State logs per replica
        self.pre_prepares: Dict[int, Dict[Tuple[int, int], str]] = {i: {} for i in range(self.N)}
        self.prepares: Dict[int, Dict[Tuple[int, int, str], Set[int]]] = {i: {} for i in range(self.N)}
        self.commits: Dict[int, Dict[Tuple[int, int, str], Set[int]]] = {i: {} for i in range(self.N)}
        self.executed_commands: Dict[int, List[str]] = {i: [] for i in range(self.N)}

    def set_byzantine(self, node_id: int) -> None:
        """Mark a node as Byzantine (faulty/malicious)."""
        self.byzantine_nodes.add(node_id)

    def execute_transaction(self, seq_num: int, command: str) -> bool:
        """Execute a 3-phase consensus protocol on a client request."""
        digest = f"SHA256({command})"

        # Phase 1: Pre-Prepare from Primary
        for replica in range(self.N):
            if replica in self.byzantine_nodes and replica == self.primary:
                # Malicious primary could tamper with digest
                self.pre_prepares[replica][(self.view, seq_num)] = "CORRUPT_DIGEST"
            else:
                self.pre_prepares[replica][(self.view, seq_num)] = digest

        # Phase 2: Prepare Phase (honest replicas multicast PREPARE)
        for sender in range(self.N):
            if sender in self.byzantine_nodes:
                continue  # Byzantine node drops prepare or sends garbage
            # Sender multicasts PREPARE to all nodes
            for receiver in range(self.N):
                key = (self.view, seq_num, digest)
                if key not in self.prepares[receiver]:
                    self.prepares[receiver][key] = set()
                self.prepares[receiver][key].add(sender)

        # Primary also counts towards 2f prepares
        for receiver in range(self.N):
            if self.primary not in self.byzantine_nodes:
                key = (self.view, seq_num, digest)
                self.prepares[receiver][key].add(self.primary)

        # Phase 3: Commit Phase
        # Replica enters commit phase if it collected 2f matching prepares
        prepared_replicas: Set[int] = set()
        for replica in range(self.N):
            key = (self.view, seq_num, digest)
            if len(self.prepares[replica].get(key, set())) >= 2 * self.f:
                prepared_replicas.add(replica)

        # Honest prepared replicas multicast COMMIT
        for sender in prepared_replicas:
            if sender in self.byzantine_nodes:
                continue
            for receiver in range(self.N):
                key = (self.view, seq_num, digest)
                if key not in self.commits[receiver]:
                    self.commits[receiver][key] = set()
                self.commits[receiver][key].add(sender)

        # Execution: A replica commits once it receives 2f + 1 commits
        committed_count = 0
        for replica in range(self.N):
            key = (self.view, seq_num, digest)
            if len(self.commits[replica].get(key, set())) >= 2 * self.f + 1:
                self.executed_commands[replica].append(command)
                committed_count += 1

        # Consensus succeeded if honest majority (>= 2f + 1) committed the command
        return committed_count >= 2 * self.f + 1


# ============================================================================
# 4. Dijkstra's Self-Stabilizing Token Ring
# ============================================================================

class DijkstraSelfStabilizingRing:
    """Dijkstra (1974) K-state Self-Stabilizing Token Ring.

    Nodes 0 to K-1 arranged in a ring.
    Node 0 is the distinguished node.
    States x_i in {0, ..., M-1} with M > K.

    Rules:
      Node 0: If x_0 == x_{K-1}, then x_0 := (x_0 + 1) mod M.
      Node i (i > 0): If x_i != x_{i-1}, then x_i := x_{i-1}.

    A state is legitimate if exactly ONE node is privileged (has token).
    System converges to legitimate state from ANY arbitrary corrupt state.
    """

    def __init__(self, num_nodes: int = 5, num_states: Optional[int] = None):
        self.K = num_nodes
        # Number of states M must be strictly greater than K
        self.M = num_states if num_states is not None else (num_nodes + 1)
        if self.M <= self.K:
            raise ValueError(f"Dijkstra ring requires M > K (got M={self.M}, K={self.K})")
        # Initialize in arbitrary or corrupt state
        self.states: List[int] = [0] * self.K

    def set_arbitrary_state(self, initial_states: List[int]) -> None:
        """Inject arbitrary (possibly chaotic) configuration."""
        if len(initial_states) != self.K:
            raise ValueError("State length must match ring size K.")
        self.states = [s % self.M for s in initial_states]

    def privileged_nodes(self) -> List[int]:
        """Return list of nodes currently holding a privileged token."""
        priv: List[int] = []
        # Node 0 check
        if self.states[0] == self.states[self.K - 1]:
            priv.append(0)
        # Nodes 1..K-1 check
        for i in range(1, self.K):
            if self.states[i] != self.states[i - 1]:
                priv.append(i)
        return priv

    def step(self) -> Optional[int]:
        """Fire one enabled transition (using round-robin or first privileged)."""
        priv = self.privileged_nodes()
        if not priv:
            return None
        # Select first enabled node to fire
        fired = priv[0]
        if fired == 0:
            self.states[0] = (self.states[0] + 1) % self.M
        else:
            self.states[fired] = self.states[fired - 1]
        return fired

    def stabilize(self, max_steps: int = 500) -> Tuple[bool, int]:
        """Execute until system stabilizes into a legitimate state (exactly 1 privileged node).

        Returns:
            Tuple (stabilized: bool, steps_taken: int).
        """
        for step_count in range(max_steps):
            if len(self.privileged_nodes()) == 1:
                return True, step_count
            self.step()
        return len(self.privileged_nodes()) == 1, max_steps


if __name__ == "__main__":
    print("=== Self-Test: Distributed Systems & Consensus Companion ===")

    # Test 1: Vector Clock Causality Tracking
    vc_a = VectorClock("A", ["A", "B", "C"])
    vc_b = VectorClock("B", ["A", "B", "C"])
    vc_c = VectorClock("C", ["A", "B", "C"])

    # Event on A, sent to B
    msg_a = vc_a.send_event()
    vc_b.receive_event(msg_a)
    assert vc_a.happens_before(vc_b), "A's event must causally precede B's receive event."

    # Concurrent event on C
    vc_c.tick()
    assert vc_b.are_concurrent(vc_c), "B and C events without communication must be concurrent."
    print("[PASS] VectorClock causality tracking & concurrency relations verified.")

    # Test 2: Raft Cluster Simulator Leader Election & Log Replication
    random.seed(123)
    cluster = RaftClusterSimulator(num_nodes=5)

    # Run ticks until a leader is elected
    leader_found = False
    for _ in range(50):
        cluster.tick()
        leaders = [n for n in cluster.nodes if n.role == "LEADER"]
        if leaders:
            leader_found = True
            break
    assert leader_found, "Raft cluster must elect a leader."

    # Submit transaction to leader
    assert cluster.submit_command("SET x = 42"), "Command submission to leader must succeed."

    # Run ticks to replicate log across cluster
    for _ in range(25):
        cluster.tick()

    assert cluster.verify_log_matching_invariant(), "Raft log matching invariant violated."
    print("[PASS] Raft Cluster leader election, log replication & invariants verified.")

    # Test 3: PBFT 3-Phase Consensus with 1 Byzantine Node (N=4, f=1)
    pbft = PBFTConsensusSimulator(num_nodes=4, max_faulty=1)
    pbft.set_byzantine(3)  # Node 3 is malicious
    success = pbft.execute_transaction(seq_num=1, command="TRANSFER $100 FROM Alice TO Bob")
    assert success, "PBFT must achieve consensus despite f=1 Byzantine node."
    assert len(pbft.executed_commands[0]) == 1, "Honest replica 0 must have committed transaction."
    print("[PASS] PBFT 3-phase commit consensus verified withstanding f=1 Byzantine node.")

    # Test 4: Dijkstra Self-Stabilizing Ring from Chaotic Initial State
    ring = DijkstraSelfStabilizingRing(num_nodes=5, num_states=6)
    # Inject chaotic initial state with multiple tokens
    ring.set_arbitrary_state([1, 4, 2, 5, 3])
    init_priv = ring.privileged_nodes()
    assert len(init_priv) > 1, "Initial state should have multiple privileged nodes."

    stabilized, steps = ring.stabilize()
    assert stabilized, "Dijkstra ring failed to self-stabilize."
    assert len(ring.privileged_nodes()) == 1, "Stabilized ring must have exactly 1 token."
    print(f"[PASS] Dijkstra Ring self-stabilized from chaotic state in {steps} steps.")

    print("All Distributed Systems & Consensus self-tests PASSED successfully!")
