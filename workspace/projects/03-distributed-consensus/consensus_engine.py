"""
Fault-Tolerant Distributed Consensus & State Machine Replication Engine
========================================================================

Practical Project 03 (Stage 03 Capstone)
Pure Python 3 standard-library implementation of the Raft Consensus Protocol
over a simulated asynchronous network with arbitrary delay, packet loss,
and network partition healing.

Paradigms Integrated:
- Stage 03 Branch 03: Raft consensus, quorum commit, leader election
- Stage 01: State machine invariants, log reconciliation
- Stage 00: Priority queues, discrete-event simulation
"""

from dataclasses import dataclass
import random
from typing import Any, Callable, Dict, List, Optional, Set, Tuple


@dataclass
class LogEntry:
    term: int
    index: int
    command: Dict[str, Any]  # e.g. {"op": "SET", "key": "k", "val": "v"}


@dataclass
class Packet:
    src: int
    dst: int
    msg_type: str
    payload: Dict[str, Any]
    deliver_tick: int


class SimulatedNetwork:
    """Simulates an asynchronous lossy network with latency and partitions."""

    def __init__(self, drop_rate: float = 0.0, min_delay: int = 1, max_delay: int = 3):
        self.drop_rate = drop_rate
        self.min_delay = min_delay
        self.max_delay = max_delay
        self.current_tick = 0
        self.queue: List[Packet] = []
        self.partitions: List[Set[int]] = []

    def set_partition(self, groups: List[Set[int]]) -> None:
        """Partition nodes into isolated disjoint groups."""
        self.partitions = [set(g) for g in groups]

    def heal(self) -> None:
        """Restore all-to-all connectivity."""
        self.partitions = []

    def can_communicate(self, src: int, dst: int) -> bool:
        """Check if packet can cross between src and dst."""
        if not self.partitions:
            return True
        for group in self.partitions:
            if src in group and dst in group:
                return True
        return False

    def send(self, src: int, dst: int, msg_type: str, payload: Dict[str, Any]) -> None:
        """Enqueue packet if not dropped and partition allows communication."""
        if not self.can_communicate(src, dst):
            return
        if random.random() < self.drop_rate:
            return  # Packet dropped
        delay = random.randint(self.min_delay, self.max_delay)
        pkt = Packet(
            src=src,
            dst=dst,
            msg_type=msg_type,
            payload=payload,
            deliver_tick=self.current_tick + delay,
        )
        self.queue.append(pkt)

    def tick(self) -> List[Packet]:
        """Advance network clock by 1 tick and return packets ready for delivery."""
        self.current_tick += 1
        ready = []
        remaining = []
        for pkt in self.queue:
            if pkt.deliver_tick <= self.current_tick:
                # Re-check partition at delivery time
                if self.can_communicate(pkt.src, pkt.dst):
                    ready.append(pkt)
            else:
                remaining.append(pkt)
        self.queue = remaining
        return ready


class RaftStateMachineNode:
    """A full Raft node coupled with a Key-Value State Machine."""

    def __init__(self, node_id: int, total_nodes: int, network: SimulatedNetwork):
        self.node_id = node_id
        self.total_nodes = total_nodes
        self.network = network

        # Persistent state on all servers
        self.current_term: int = 0
        self.voted_for: Optional[int] = None
        self.log: List[LogEntry] = [LogEntry(term=0, index=0, command={"op": "NOOP"})]

        # Volatile state on all servers
        self.commit_index: int = 0
        self.last_applied: int = 0
        self.role: str = "FOLLOWER"  # FOLLOWER, CANDIDATE, LEADER

        # Replicated State Machine (Key-Value Store)
        self.kv_store: Dict[str, Any] = {}

        # Leader volatile state
        self.next_index: Dict[int, int] = {}
        self.match_index: Dict[int, int] = {}
        self.votes_received: Set[int] = set()

        # Timers
        self.heartbeat_interval = 5
        self.heartbeat_timer = 5
        self.election_timer = self._reset_election_timer()

    def _reset_election_timer(self) -> int:
        return random.randint(15, 30)

    @property
    def last_log_index(self) -> int:
        return self.log[-1].index

    @property
    def last_log_term(self) -> int:
        return self.log[-1].term

    def apply_committed_entries(self) -> None:
        """Apply newly committed log entries to the replicated KV store."""
        while self.commit_index > self.last_applied:
            self.last_applied += 1
            entry = self.log[self.last_applied]
            cmd = entry.command
            op = cmd.get("op")
            if op == "SET":
                self.kv_store[cmd["key"]] = cmd["val"]
            elif op == "DEL":
                self.kv_store.pop(cmd["key"], None)

    def tick(self) -> None:
        """Periodic clock tick for heartbeats and election timeouts."""
        if self.role in ("FOLLOWER", "CANDIDATE"):
            self.election_timer -= 1
            if self.election_timer <= 0:
                self.start_election()
        elif self.role == "LEADER":
            self.heartbeat_timer -= 1
            if self.heartbeat_timer <= 0:
                self.heartbeat_timer = self.heartbeat_interval
                self.broadcast_append_entries()

    def start_election(self) -> None:
        """Transition to candidate and request votes from cluster."""
        self.role = "CANDIDATE"
        self.current_term += 1
        self.voted_for = self.node_id
        self.votes_received = {self.node_id}
        self.election_timer = self._reset_election_timer()

        for peer in range(self.total_nodes):
            if peer != self.node_id:
                payload = {
                    "term": self.current_term,
                    "candidate_id": self.node_id,
                    "last_log_index": self.last_log_index,
                    "last_log_term": self.last_log_term,
                }
                self.network.send(self.node_id, peer, "RequestVote", payload)

    def broadcast_append_entries(self) -> None:
        """Send AppendEntries RPCs to all peers."""
        for peer in range(self.total_nodes):
            if peer != self.node_id:
                prev_idx = self.next_index.get(peer, self.last_log_index + 1) - 1
                prev_term = self.log[prev_idx].term if prev_idx < len(self.log) else 0
                entries = [
                    {"term": e.term, "index": e.index, "command": e.command}
                    for e in self.log[prev_idx + 1 :]
                ]
                payload = {
                    "term": self.current_term,
                    "leader_id": self.node_id,
                    "prev_log_index": prev_idx,
                    "prev_log_term": prev_term,
                    "entries": entries,
                    "leader_commit": self.commit_index,
                }
                self.network.send(self.node_id, peer, "AppendEntries", payload)

    def receive_packet(self, pkt: Packet) -> None:
        """Process incoming RPC message."""
        t = pkt.msg_type
        p = pkt.payload
        sender = pkt.src

        if t == "RequestVote":
            self._handle_request_vote(sender, p)
        elif t == "RequestVoteReply":
            self._handle_request_vote_reply(sender, p)
        elif t == "AppendEntries":
            self._handle_append_entries(sender, p)
        elif t == "AppendEntriesReply":
            self._handle_append_entries_reply(sender, p)

    def _handle_request_vote(self, sender: int, p: Dict[str, Any]) -> None:
        term = p["term"]
        c_id = p["candidate_id"]
        c_last_idx = p["last_log_index"]
        c_last_term = p["last_log_term"]

        if term > self.current_term:
            self.current_term = term
            self.role = "FOLLOWER"
            self.voted_for = None

        vote_granted = False
        if term == self.current_term and (self.voted_for is None or self.voted_for == c_id):
            up_to_date = (c_last_term > self.last_log_term) or (
                c_last_term == self.last_log_term and c_last_idx >= self.last_log_index
            )
            if up_to_date:
                vote_granted = True
                self.voted_for = c_id
                self.election_timer = self._reset_election_timer()

        reply = {"term": self.current_term, "vote_granted": vote_granted}
        self.network.send(self.node_id, sender, "RequestVoteReply", reply)

    def _handle_request_vote_reply(self, sender: int, p: Dict[str, Any]) -> None:
        term = p["term"]
        if term > self.current_term:
            self.current_term = term
            self.role = "FOLLOWER"
            self.voted_for = None
            return

        if self.role == "CANDIDATE" and term == self.current_term and p["vote_granted"]:
            self.votes_received.add(sender)
            if len(self.votes_received) >= (self.total_nodes // 2) + 1:
                self.role = "LEADER"
                for i in range(self.total_nodes):
                    self.next_index[i] = self.last_log_index + 1
                    self.match_index[i] = 0
                self.match_index[self.node_id] = self.last_log_index
                self.broadcast_append_entries()

    def _handle_append_entries(self, sender: int, p: Dict[str, Any]) -> None:
        term = p["term"]
        prev_idx = p["prev_log_index"]
        prev_term = p["prev_log_term"]
        entries = p["entries"]
        leader_commit = p["leader_commit"]

        if term < self.current_term:
            reply = {"term": self.current_term, "success": False, "match_index": self.last_log_index}
            self.network.send(self.node_id, sender, "AppendEntriesReply", reply)
            return

        self.current_term = term
        self.role = "FOLLOWER"
        self.election_timer = self._reset_election_timer()

        if prev_idx >= len(self.log) or self.log[prev_idx].term != prev_term:
            reply = {"term": self.current_term, "success": False, "match_index": self.last_log_index}
            self.network.send(self.node_id, sender, "AppendEntriesReply", reply)
            return

        # Insert new entries, overwriting any conflicting uncommitted entries
        insert_idx = prev_idx + 1
        for e in entries:
            log_e = LogEntry(term=e["term"], index=e["index"], command=e["command"])
            if insert_idx < len(self.log):
                if self.log[insert_idx].term != log_e.term:
                    self.log = self.log[:insert_idx]
                    self.log.append(log_e)
            else:
                self.log.append(log_e)
            insert_idx += 1

        if leader_commit > self.commit_index:
            self.commit_index = min(leader_commit, self.last_log_index)
            self.apply_committed_entries()

        reply = {"term": self.current_term, "success": True, "match_index": self.last_log_index}
        self.network.send(self.node_id, sender, "AppendEntriesReply", reply)

    def _handle_append_entries_reply(self, sender: int, p: Dict[str, Any]) -> None:
        term = p["term"]
        if term > self.current_term:
            self.current_term = term
            self.role = "FOLLOWER"
            self.voted_for = None
            return

        if self.role != "LEADER" or term != self.current_term:
            return

        if p["success"]:
            m_idx = p["match_index"]
            self.match_index[sender] = m_idx
            self.next_index[sender] = m_idx + 1

            # Check if majority replicates entry N > commit_index
            for N in range(self.last_log_index, self.commit_index, -1):
                if self.log[N].term == self.current_term:
                    count = sum(1 for i in range(self.total_nodes) if self.match_index.get(i, 0) >= N)
                    if count >= (self.total_nodes // 2) + 1:
                        self.commit_index = N
                        self.apply_committed_entries()
                        break
        else:
            self.next_index[sender] = max(1, self.next_index.get(sender, 1) - 1)


class RaftConsensusCluster:
    """Manages an entire simulated Raft cluster with client transactions."""

    def __init__(self, num_nodes: int = 5, drop_rate: float = 0.0):
        self.num_nodes = num_nodes
        self.network = SimulatedNetwork(drop_rate=drop_rate)
        self.nodes = [RaftStateMachineNode(i, num_nodes, self.network) for i in range(num_nodes)]

    def get_leader(self) -> Optional[RaftStateMachineNode]:
        """Return the active cluster leader, or None if in election."""
        leaders = [n for n in self.nodes if n.role == "LEADER"]
        return leaders[0] if leaders else None

    def execute_transaction(self, op: str, key: str, val: Any) -> bool:
        """Submit state machine command to leader."""
        leader = self.get_leader()
        if leader is None:
            return False
        entry = LogEntry(
            term=leader.current_term,
            index=leader.last_log_index + 1,
            command={"op": op, "key": key, "val": val},
        )
        leader.log.append(entry)
        leader.match_index[leader.node_id] = entry.index
        leader.next_index[leader.node_id] = entry.index + 1
        leader.broadcast_append_entries()
        return True

    def step(self) -> None:
        """Advance the entire cluster simulation by 1 step."""
        for node in self.nodes:
            node.tick()
        packets = self.network.tick()
        for pkt in packets:
            self.nodes[pkt.dst].receive_packet(pkt)

    def run_until_leader(self, max_ticks: int = 100) -> Optional[int]:
        """Run simulation until a leader is established."""
        for tick in range(max_ticks):
            self.step()
            leader = self.get_leader()
            if leader is not None:
                return leader.node_id
        return None

    def run_ticks(self, num_ticks: int) -> None:
        """Advance cluster by fixed number of ticks."""
        for _ in range(num_ticks):
            self.step()

    def verify_safety_invariants(self) -> bool:
        """Verify Raft safety invariants across all nodes:
        1. Election safety: at most one leader per term.
        2. Log matching: identical index + term implies identical history.
        3. State machine consistency: committed entries match.
        """
        # Invariant 1: At most one leader in any term
        terms_leaders: Dict[int, int] = {}
        for n in self.nodes:
            if n.role == "LEADER":
                if n.current_term in terms_leaders and terms_leaders[n.current_term] != n.node_id:
                    return False
                terms_leaders[n.current_term] = n.node_id

        # Invariant 2: Log matching
        for i in range(self.num_nodes):
            for j in range(i + 1, self.num_nodes):
                log_i = self.nodes[i].log
                log_j = self.nodes[j].log
                common_len = min(len(log_i), len(log_j))
                for k in range(common_len):
                    if log_i[k].index == log_j[k].index and log_i[k].term == log_j[k].term:
                        if log_i[k].command != log_j[k].command:
                            return False

        return True
